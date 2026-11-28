import argparse
import sys

# The tools can be installed inside the project being audited.
sys.dont_write_bytecode = True
from common import *
def run():
    p=argparse.ArgumentParser(description='Bounded read-only metadata inventory; no symlink traversal.'); p.add_argument('root'); p.add_argument('--depth',type=int,default=2); p.add_argument('--limit',type=int,default=2000); p.add_argument('--git',action='store_true'); a=p.parse_args(); root=root_path(a.root)
    result=scan(root,a.depth,a.limit); result['root']=str(root)
    if a.git:
        top=git(root,'rev-parse','--show-toplevel'); result['git']={'top_level':top,'head':git(root,'rev-parse','HEAD') if top else None,'dirty':None}
        if top and Path(top).resolve()==root:
            status=git(root,'status','--porcelain','--untracked-files=normal'); result['git']['dirty']=bool(status) if status is not None else None
    return emit(result,2 if result['unreadable'] or result['limit_reached'] else 0)
if __name__=='__main__': sys.exit(main(run))
