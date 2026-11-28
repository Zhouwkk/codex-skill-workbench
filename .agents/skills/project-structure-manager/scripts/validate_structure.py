import argparse
import sys

# The tools can be installed inside the project being audited.
sys.dont_write_bytecode = True
from common import *
NATIVE={'README.md','AGENTS.md','.gitignore','.git','.github','.agents','LICENSE','LICENSE.md','COPYING','NOTICE','CHANGELOG.md','CONTRIBUTING.md','pyproject.toml','uv.lock','poetry.lock','requirements.txt','environment.yaml','environment.yml','setup.py','setup.cfg','package.json','package-lock.json','pnpm-lock.yaml','yarn.lock','Dockerfile','Makefile','.env.example','.python-version','.dockerignore','.pre-commit-config.yaml','.editorconfig','.gitmodules','Cargo.toml','Cargo.lock','go.mod','go.sum'}
def run():
    p=argparse.ArgumentParser(description='Shallow structure check; explicit policy makes selected paths enforceable.'); p.add_argument('root'); p.add_argument('--policy'); a=p.parse_args(); root=root_path(a.root); policy=read_json(a.policy) if a.policy else {}; errors=[]; warnings=[]
    exceptions={}
    for e in policy.get('root_exceptions',[]):
        path=str(relpath(e['path'])); reason=e['reason'];
        if '/' in path or not isinstance(reason,str) or not reason.strip(): raise ValueError('root exception requires a single component and reason')
        exceptions[path]=reason
    for path in policy.get('required_paths',[]):
        try:
            if not safe(root,path).exists(): errors.append({'path':path,'issue':'required path missing'})
        except ValueError as e: errors.append({'path':path,'issue':str(e)})
    for e in policy.get('placements',[]):
        path=e['path']; role=e['role']; q=relpath(path)
        if role not in ROLES: raise ValueError('unknown role '+role)
        if q.parts[0]!=role and q.parts[0] not in exceptions: errors.append({'path':path,'issue':'declared placement outside standard role '+role})
        try:
            if not safe(root,path).exists(): errors.append({'path':path,'issue':'declared path missing'})
        except ValueError as x: errors.append({'path':path,'issue':str(x)})
    for name in ('README.md','AGENTS.md'):
        if not (root/name).is_file(): warnings.append({'path':name,'issue':'verify equivalent navigation/rule entry'})
    for f in root.iterdir():
        n=f.name
        if n in ROLES:
            if f.is_symlink() or not f.is_dir(): warnings.append({'path':n,'issue':'standard location is not a normal directory; verify declared storage boundary'})
            continue
        if n in NATIVE or n in SKIP or n in exceptions: continue
        warnings.append({'path':n,'issue':'unclassified root entry; check actual role or native exception'})
    return emit({'scope':'root entries and explicitly declared paths only; not semantic compliance','errors':errors,'warnings':warnings,'exceptions':exceptions},1 if errors else 0)
if __name__=='__main__': sys.exit(main(run))
