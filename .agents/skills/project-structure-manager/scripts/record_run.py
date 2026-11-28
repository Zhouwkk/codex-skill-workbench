import argparse,uuid,datetime,re,signal
from common import *
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write(path,data):
    temp=path.with_suffix('.tmp');
    with temp.open('x',encoding='utf-8') as f: json.dump(data,f,ensure_ascii=False,indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())
    os.replace(temp,path)
def run():
    p=argparse.ArgumentParser(description='Explicit execution only: allocate run directory, record metadata and exit status; inherits console; no raw logs.'); p.add_argument('root'); p.add_argument('--task',required=True); p.add_argument('--metadata',help='user-reviewed JSON file; no secrets'); p.add_argument('--record-argv',action='store_true',help='opt in only after verifying no secrets'); p.add_argument('--run-root',default='outputs/runs'); p.add_argument('--cwd',default='.',help='project-relative existing directory'); raw=sys.argv[1:]; sep=raw.index('--') if '--' in raw else len(raw); a=p.parse_args(raw[:sep]); cmd=raw[sep+1:];
    if not cmd: raise ValueError('command required after --')
    root=root_path(a.root); cwd=root if a.cwd=='.' else safe(root,a.cwd)
    if not cwd.is_dir(): raise ValueError('cwd missing')
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,64}',a.task): raise ValueError('task must be 1–64 safe characters')
    meta=read_json(a.metadata) if a.metadata else {}; out=safe(root,a.run_root); out.mkdir(parents=True,exist_ok=True)
    rid=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')+'_'+a.task+'_'+uuid.uuid4().hex[:12]; d=out/rid; d.mkdir(mode=0o700)
    top=git(root,'rev-parse','--show-toplevel'); status=git(root,'status','--porcelain','--untracked-files=normal') if top and Path(top).resolve()==root else None
    record={'run_id':rid,'task':a.task,'started_at':now(),'status':'running','cwd':str(cwd.relative_to(root)),'argv':cmd if a.record_argv else None,'argv_status':'recorded' if a.record_argv else 'not recorded; privacy default','code':{'commit':git(root,'rev-parse','HEAD') if status is not None else None,'dirty':bool(status) if status is not None else None,'snapshot':'not captured'},'metadata':meta,'logs':'console only; application may write sanitized logs to PROJECT_RUN_DIR'}
    path=d/'run.json'; write(path,record); print('Run directory: '+str(d),file=sys.stderr,flush=True)
    try:
        proc=subprocess.Popen(cmd,cwd=cwd,env={**os.environ,'PROJECT_RUN_DIR':str(d),'PROJECT_RUN_ID':rid})
        try: rc=proc.wait()
        except KeyboardInterrupt:
            try: rc=proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                record['status']='unknown'; record['note']='interrupted wrapper; child state not verified'; return 130
            record['status']='interrupted'; record['exit_code']=rc; return 130
        record['exit_code']=rc; record['status']='completed' if rc==0 else 'interrupted' if rc<0 else 'failed'; return rc if rc>=0 else 128-rc
    except OSError as e: record['status']='failed'; record['error_type']=type(e).__name__; return 1
    finally: record['finished_at']=now(); write(path,record)
if __name__=='__main__': sys.exit(main(run))
