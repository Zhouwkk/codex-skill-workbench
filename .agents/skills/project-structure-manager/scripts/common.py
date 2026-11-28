import json, os, sys, hashlib, subprocess
from pathlib import Path, PurePosixPath

SKIP={'.git','.venv','venv','node_modules','__pycache__','.pytest_cache','.mypy_cache','.cache'}
ROLES={'src','scripts','configs','data','outputs','docs','reports','tests','notebooks','external','archive'}

def root_path(value):
    p=Path(value).expanduser().resolve(strict=True)
    if not p.is_dir() or p==Path(p.anchor) or p==Path.home().resolve(): raise ValueError('choose a specific project directory, not home or filesystem root')
    return p

def relpath(s):
    if not isinstance(s,str) or not s or '\\' in s or '\x00' in s: raise ValueError('invalid relative path')
    p=PurePosixPath(s)
    if p.is_absolute() or any(x in ('..','.') for x in s.split('/')) or not p.parts or p.parts[0]=='.git': raise ValueError('unsafe relative path: '+s)
    return p

def safe(root,s):
    p=root
    for part in relpath(s).parts:
        if p.exists() and not p.is_dir(): raise ValueError('non-directory ancestor: '+s)
        p=p/part
        if p.is_symlink(): raise ValueError('symlink boundary: '+s)
    return p

def read_json(path):
    with open(path,encoding='utf-8') as f: return json.load(f)

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def git(root,*args):
    try:
        r=subprocess.run(['git','--no-optional-locks','-C',str(root),*args],capture_output=True,text=True,timeout=8,env={**os.environ,'GIT_OPTIONAL_LOCKS':'0','GIT_TERMINAL_PROMPT':'0'})
        return r.stdout.strip() if r.returncode==0 else None
    except (OSError,subprocess.TimeoutExpired): return None

def emit(data,code=0):
    print(json.dumps(data,ensure_ascii=False,indent=2)); return code

def main(fn):
    try: return fn()
    except (OSError,ValueError,KeyError,TypeError) as e: return emit({'status':'error','message':str(e)},2)

def scan(root,depth,limit):
    if not 0<=depth<=30 or not 1<=limit<=100000: raise ValueError('depth 0–30, limit 1–100000')
    records=[]; errors=[]; omitted=[]; truncated=False
    def visit(d,lev):
        nonlocal truncated
        if lev>depth: return
        try:
            with os.scandir(d) as it:
                for e in it:
                    if len(records)>=limit: truncated=True; return
                    p=Path(e.path); r=p.relative_to(root).as_posix()
                    try:
                        if e.is_symlink(): records.append({'path':r,'kind':'symlink','followed':False}); continue
                        if e.is_dir(follow_symlinks=False):
                            records.append({'path':r,'kind':'directory'})
                            if e.name in SKIP or lev==depth: omitted.append(r)
                            else: visit(p,lev+1)
                        elif e.is_file(follow_symlinks=False): records.append({'path':r,'kind':'file','bytes':e.stat(follow_symlinks=False).st_size})
                        else: records.append({'path':r,'kind':'special'})
                    except OSError: errors.append(r)
                    if truncated: return
        except OSError: errors.append(d.relative_to(root).as_posix())
    visit(root,1 if depth else 0)
    return {'entries':sorted(records,key=lambda x:x['path']),'limit_reached':truncated,'unreadable':errors,'not_descended':omitted,'depth':depth,'limit':limit}
