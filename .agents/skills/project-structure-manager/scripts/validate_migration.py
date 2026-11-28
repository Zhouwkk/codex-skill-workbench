import argparse
import sys

# The tools can be installed inside the project being audited.
sys.dont_write_bytecode = True
from common import *
def run():
    p=argparse.ArgumentParser(description='Read-only file migration preflight and postflight; stdout baseline must be saved externally.'); p.add_argument('root'); p.add_argument('plan'); p.add_argument('--phase',choices=['before','after'],required=True); p.add_argument('--baseline'); p.add_argument('--max-bytes',type=int,default=64*1024*1024,help='total hash budget'); a=p.parse_args(); root=root_path(a.root); plan=read_json(a.plan); entries=plan['entries']; errors=[]; records=[]; seen_s=set(); seen_t=set(); budget=a.max_bytes
    if not isinstance(entries,list) or not entries or budget<0: raise ValueError('nonempty entries and nonnegative byte budget required')
    for e in entries:
        s,t,act=e['source'],e['target'],e['action']; s=str(relpath(s)); t=str(relpath(t));
        if act not in ('move','rewrite','preserve') or (act=='preserve' and s!=t) or (act=='move' and s==t): raise ValueError('invalid action or endpoints')
        if s in seen_s or t in seen_t: errors.append({'source':s,'target':t,'issue':'duplicate mapping'})
        seen_s.add(s); seen_t.add(t)
        records.append({'source':s,'target':t,'action':act})
    if len(seen_t)!=len(records) or len(seen_s)!=len(records): return emit({'errors':errors},1)
    # Disallow cross-entry swaps/overlap; use separately authorized batches.
    for r in records:
        if r['target']!=r['source'] and r['target'] in seen_s: errors.append({'target':r['target'],'issue':'overlap with source; separate batches'})
        if any(x in seen_t for x in [str(p) for p in PurePosixPath(r['target']).parents if str(p)!='.']): errors.append({'target':r['target'],'issue':'target ancestor is also a file target'})
    if a.phase=='after':
        if not a.baseline: raise ValueError('after requires baseline')
        baseline=read_json(a.baseline)
        if baseline.get('phase')!='before' or baseline.get('errors') or baseline.get('unknown'): raise ValueError('baseline mismatch or incomplete preflight')
        mapping = [{key: row[key] for key in ('source', 'target', 'action')}
                   for row in baseline['records']]
        if records != mapping:
            raise ValueError('baseline mapping differs from plan')
        old={r['source']:r for r in baseline['records']}
    unknown=[]
    for r in records:
        s,t,act=r['source'],r['target'],r['action']
        try:
            src,dst=safe(root,s),safe(root,t)
            if a.phase=='before' and s!=t and (dst.exists() or dst.is_symlink()): errors.append({'target':t,'issue':'target already exists'})
            f=src if a.phase=='before' else dst
            if not f.is_file(): errors.append({'path':str(f.relative_to(root)),'issue':'expected regular file missing'}); continue
            if a.phase=='after' and s!=t and src.exists(): errors.append({'source':s,'issue':'source still present; verify actual move'})
            size=f.stat().st_size; r['bytes']=size
            if act == 'rewrite':
                if a.phase == 'after':
                    r['requires_functional_verification'] = True
                continue
            if size>budget: unknown.append({'path':str(f.relative_to(root)),'reason':'hash budget exceeded'}); continue
            budget-=size; r['sha256']=sha(f)
            if a.phase=='after' and old[s].get('sha256')!=r['sha256']: errors.append({'target':t,'issue':'content hash changed'})
        except (OSError,ValueError) as e: errors.append({'source':s,'issue':str(e)})
    return emit({'phase':a.phase,'records':records,'errors':errors,'unknown':unknown,'scope':'explicit regular file entries only; not backup or functional proof'},1 if errors else 2 if unknown else 0)
if __name__=='__main__': sys.exit(main(run))
