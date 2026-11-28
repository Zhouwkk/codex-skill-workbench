import argparse,re
from urllib.parse import urlsplit,unquote
import sys

# The tools can be installed inside the project being audited.
sys.dont_write_bytecode = True
from common import *
LINK=re.compile(r'(?<!!)\[[^\]\n]+\]\(\s*(<[^>\n]+>|[^\s()]+)(?:\s+[^)\n]+)?\)')
# Backtick runs of the same length delimit a code span, even across a soft newline.
CODE_SPAN = re.compile(r'(?<![\\`])(`+)(?!`).*?(?<!`)\1(?!`)', re.DOTALL)


def prose_lines(text):
    paragraph = []
    fence = None
    for number, line in enumerate([*text.splitlines(), ''], 1):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            continue
        if marker or not line.strip():
            if paragraph:
                prose = CODE_SPAN.sub(lambda m: re.sub(r'[^\n]', ' ', m[0]), '\n'.join(paragraph))
                yield from enumerate(prose.split('\n'), number - len(paragraph))
                paragraph.clear()
            if marker:
                fence = marker[1]
        else:
            paragraph.append(line)


def run():
    p=argparse.ArgumentParser(description='Check simple relative Markdown inline link targets; no external traversal.'); p.add_argument('root'); p.add_argument('--file',action='append'); p.add_argument('--max-files',type=int,default=50); p.add_argument('--max-bytes',type=int,default=262144); a=p.parse_args(); root=root_path(a.root)
    if not 1<=a.max_files<=1000 or not 1<=a.max_bytes<=5000000: raise ValueError('invalid limits')
    inventory=scan(root,2,3000) if not a.file else None; names=a.file or [x['path'] for x in inventory['entries'] if x['kind']=='file' and x['path'].lower().endswith('.md')]; truncated=len(names)>a.max_files or bool(inventory and (inventory['limit_reached'] or inventory['unreadable'])); errors=[]; unknown=[]; count=0; checked=[]
    for name in names[:a.max_files]:
        try:
            f=safe(root,name)
            if not f.is_file() or f.stat().st_size>a.max_bytes: unknown.append({'file':name,'reason':'missing, nonregular or over byte limit'}); continue
            text=f.read_text(encoding='utf-8'); checked.append(name)
        except (OSError,ValueError,UnicodeError) as e: unknown.append({'file':name,'reason':type(e).__name__}); continue
        for i, line in prose_lines(text):
            for m in LINK.finditer(line):
                raw=m[1].strip('<>'); u=urlsplit(raw)
                if u.scheme or u.netloc or not u.path or u.path.startswith('/'): continue
                # Normalize .. lexically, never dereference a link.
                target=Path(os.path.normpath(str(f.parent/unquote(u.path))))
                try: relative=target.relative_to(root).as_posix()
                except ValueError: unknown.append({'file':name,'line':i,'reason':'outside root'}); continue
                try: t=root if relative=='.' else safe(root,relative)
                except ValueError: unknown.append({'file':name,'line':i,'reason':'symlink or unsafe path'}); continue
                count+=1
                if not t.exists(): errors.append({'file':name,'line':i,'target':relative,'issue':'target missing'})
    return emit({'checked_files':checked,'links_checked':count,'errors':errors,'unknown':unknown,'file_limit_reached':truncated,'scope':'simple inline Markdown paths only; not anchors, code, reference links or semantic cwd'},1 if errors else 2 if unknown or truncated else 0)
if __name__=='__main__': sys.exit(main(run))
