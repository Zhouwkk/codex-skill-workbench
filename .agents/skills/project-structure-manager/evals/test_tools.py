"""Isolated synthetic fixtures, no target project execution except toy run wrapper."""
import json, os, shutil, sys, tempfile, unittest, subprocess
from pathlib import Path
S=Path(__file__).resolve().parents[1]/'scripts'
class Tools(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.base=Path(self.tmp.name); self.root=self.base/'project'; self.root.mkdir()
    def f(self,path,content='x'):
        p=self.root/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(content); return p
    def j(self,name,value):
        p=self.base/name; p.write_text(json.dumps(value)); return p
    def tool(self,name,*args,code=0):
        r=subprocess.run([sys.executable,str(S/(name+'.py')),str(self.root),*map(str,args)],capture_output=True,text=True)
        self.assertEqual(r.returncode,code,r.stdout+r.stderr); return json.loads(r.stdout)
    def plan(self,entries):return self.j('plan.json',{'entries':entries})
    def test_scan_symlink(self):
        self.f('src/main.py'); (self.root/'external-link').symlink_to(self.base,target_is_directory=True)
        result=self.tool('inspect_project','--depth',3)
        self.assertIn({'path':'external-link','kind':'symlink','followed':False},result['entries'])
        self.assertFalse(any(x['path'].startswith('external-link/') for x in result['entries']))
    def test_scan_bound(self):
        for i in range(5):self.f(str(i))
        self.assertTrue(self.tool('inspect_project','--limit',2,code=2)['limit_reached'])
    def test_native_root_warning(self):
        self.f('main.py'); r=self.tool('validate_structure'); self.assertTrue(any(x['path']=='main.py' for x in r['warnings']))
    def test_policy_exception(self):
        self.f('app/main.py'); policy=self.j('policy.json',{'root_exceptions':[{'path':'app','reason':'native contract'}],'placements':[{'path':'app/main.py','role':'src'}]})
        self.assertFalse(self.tool('validate_structure','--policy',policy)['errors'])
    def test_policy_violation(self):
        self.f('run.py'); policy=self.j('policy.json',{'placements':[{'path':'run.py','role':'scripts'}]}); self.tool('validate_structure','--policy',policy,code=1)
    def test_required_missing(self):
        p=self.j('policy.json',{'required_paths':['README.md']}); self.tool('validate_structure','--policy',p,code=1)
    def test_links(self):
        self.f('src/main.py'); self.f('README.md','[ok](src/main.py)\n[broken](missing.md)\n```md\n[ignore](missing2.md)\n```\n[web](https://example.com)')
        r=self.tool('check_references','--file','README.md',code=1); self.assertEqual(r['links_checked'],2); self.assertEqual(len(r['errors']),1)
    def test_link_escape(self):
        self.f('README.md','[outside](../secret.txt)'); self.assertTrue(self.tool('check_references','--file','README.md',code=2)['unknown'])
    def test_audit_no_target_writes(self):
        installed = self.root / '.agents/skills/project-structure-manager/scripts'
        shutil.copytree(S, installed, ignore=shutil.ignore_patterns('__pycache__'))
        self.f('README.md', '[entry](src/main.py)')
        self.f('src/main.py')
        plan = self.plan([{'source':'src/main.py', 'target':'src/main.py', 'action':'preserve'}])
        def contents():
            return {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        before = contents()
        for name, args in [('inspect_project', []), ('validate_structure', []),
                           ('check_references', ['--file', 'README.md']),
                           ('validate_migration', [plan, '--phase', 'before'])]:
            with self.subTest(tool=name):
                subprocess.run([sys.executable, str(installed / (name + '.py')), self.root, *args],
                               capture_output=True, check=True)
                self.assertEqual(before, contents())

    def test_link_examples_and_real_links(self):
        self.f('README.md', 'Example `[fake](one.md)` and [real](missing.md).\n'
                            'Also ``a ` literal\n[fake](two.md)`` and [`code`](README.md).')
        report = self.tool('check_references', '--file', 'README.md', code=1)
        self.assertEqual(report['links_checked'], 2)
        self.assertEqual([(e['line'], e['target']) for e in report['errors']], [(1, 'missing.md')])

    def test_rewrite_budget_and_plan_identity(self):
        doc = self.f('README.md', 'old content')
        plan = self.plan([{'source':doc.name, 'target':doc.name, 'action':'rewrite'}])
        before = self.tool('validate_migration', plan, '--phase', 'before', '--max-bytes', 0)
        self.assertNotIn('sha256', before['records'][0])
        baseline = self.j('baseline.json', before)
        doc.write_text('revised content')
        after = self.tool('validate_migration', plan, '--phase', 'after', '--baseline', baseline,
                          '--max-bytes', 0)
        self.assertTrue(after['records'][0]['requires_functional_verification'])
        other = self.plan([{'source':doc.name, 'target':'docs/README.md', 'action':'rewrite'}])
        mismatch = self.tool('validate_migration', other, '--phase', 'after', '--baseline', baseline, code=2)
        self.assertIn('mapping', mismatch['message'])

    def test_migration_hash(self):
        src=self.f('old.py'); plan=self.plan([{'source':'old.py','target':'src/main.py','action':'move'}]); b=self.tool('validate_migration',plan,'--phase','before'); bp=self.j('baseline.json',b); (self.root/'src').mkdir(); src.rename(self.root/'src/main.py'); self.tool('validate_migration',plan,'--phase','after','--baseline',bp); self.f('src/main.py','changed'); self.tool('validate_migration',plan,'--phase','after','--baseline',bp,code=1)
    def test_migration_collision(self):
        self.f('old.py'); self.f('src/main.py'); p=self.plan([{'source':'old.py','target':'src/main.py','action':'move'}]); self.tool('validate_migration',p,'--phase','before',code=1)
    def test_migration_traversal(self):
        self.f('old.py'); p=self.plan([{'source':'old.py','target':'../oops','action':'move'}]); self.tool('validate_migration',p,'--phase','before',code=2)
    def test_migration_symlink(self):
        self.f('old.py'); (self.root/'src').symlink_to(self.base,target_is_directory=True); p=self.plan([{'source':'old.py','target':'src/main.py','action':'move'}]); self.tool('validate_migration',p,'--phase','before',code=1)
    def test_hash_budget(self):
        self.f('old.py'); p=self.plan([{'source':'old.py','target':'src/main.py','action':'move'}]); self.tool('validate_migration',p,'--phase','before','--max-bytes',0,code=2)
    def test_migration_parent_conflict(self):
        self.f('old.py'); self.f('src'); p=self.plan([{'source':'old.py','target':'src/main.py','action':'move'}]); self.tool('validate_migration',p,'--phase','before',code=1)
    def test_record_run(self):
        for expected in (0,7):
            r=subprocess.run([sys.executable,str(S/'record_run.py'),str(self.root),'--task','test','--',sys.executable,'-c',f'raise SystemExit({expected})'],capture_output=True,text=True); self.assertEqual(r.returncode,expected,r.stderr)
        records=[json.loads(p.read_text()) for p in self.root.glob('outputs/runs/*/run.json')]; self.assertEqual(len(records),2); self.assertEqual({r['status'] for r in records},{'completed','failed'}); self.assertTrue(all(r['argv'] is None for r in records))
    def test_run_symlink(self):
        (self.root/'outputs').symlink_to(self.base,target_is_directory=True); self.tool('record_run','--task','test','--',sys.executable,'-c','pass',code=2); self.assertFalse((self.base/'runs').exists())
if __name__=='__main__': unittest.main(verbosity=2)
