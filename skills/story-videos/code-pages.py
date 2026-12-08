# Usage: <cache>/venv/bin/python code-pages.py <video-dir>
# Builds dark, syntax-highlighted pages for a code walkthrough into <video-dir>/site/, from
# <video-dir>/pages.json. Scenarios open them with ctx.go(name) and highlight with ctx.focus(from, to).
#
# pages.json:
# {
#   "repo": "/home/user/trybe",
#   "title": "Package yield prototype: what changed",
#   "overview": { "range": "origin/main...HEAD", "paths": ["packages/shop"], "exclude": ["tests/", "lang/"] },
#   "pages": [
#     { "name": "gate", "file": "packages/shop/app/PackageYield/PackageYieldGate.php" },
#     { "name": "helper", "file": "packages/shop/app/Basket/PackageHelper.php", "diff": "origin/main...HEAD" }
#   ]
# }
# A page with "diff" shows that file's diff (new file tag "change only"); without it, the whole file
# at the working tree. "overview" adds an overview page listing new and changed files with line counts.
import html, json, os, subprocess, sys
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import DiffLexer, TextLexer, get_lexer_for_filename

d = sys.argv[1]
cfg = json.load(open(os.path.join(d, 'pages.json')))
repo = cfg.get('repo', '/home/user/trybe')
os.makedirs(os.path.join(d, 'site'), exist_ok=True)
fmt = HtmlFormatter(style='github-dark', nowrap=True)
CSS = fmt.get_style_defs('.code') + """
body{margin:0;background:#0d1117;color:#e6edf3;font-family:Inter,system-ui,sans-serif}
header{position:sticky;top:0;background:#161b22;border-bottom:1px solid #30363d;padding:14px 28px;z-index:2}
header .path{font:600 17px 'JetBrains Mono',ui-monospace,monospace;color:#79c0ff}
header .tag{display:inline-block;margin-left:12px;padding:2px 10px;border-radius:12px;font-size:13px;font-weight:600}
.new{background:#1f6f43;color:#d2ffe0}.mod{background:#8a5a00;color:#fff3d1}
.code{font:15px/1.55 'JetBrains Mono',ui-monospace,monospace;padding:16px 0 60vh}
.ln{display:block;padding:0 28px;white-space:pre;transition:background .4s,opacity .4s}
.ln i{display:inline-block;width:44px;color:#6e7681;font-style:normal;user-select:none}
.dim .ln{opacity:.45}.dim .ln.on{opacity:1;background:#1f2a3a;box-shadow:inset 4px 0 #58a6ff}
.wrap{display:grid;grid-template-columns:1fr 1fr;gap:28px;padding:24px 28px}h2{margin:0 0 4px;font-size:20px}p.s{margin:0 0 12px;color:#8b949e}
ul{list-style:none;margin:0;padding:0;font:13px/1.7 'JetBrains Mono',monospace}li{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}li .n{display:inline-block;width:78px;color:#3fb950}.m li .n{color:#d29922}
"""
JS = """<script>
function focusText(a,b){const L=[...document.querySelectorAll('.ln')];let s=L.findIndex(l=>l.textContent.includes(a));if(s<0)return 'no line containing: '+a;
let e=b?L.findIndex((l,i)=>i>=s&&l.textContent.includes(b)):s;if(e<0)e=s;document.querySelector('.code').classList.add('dim');
L.forEach((l,i)=>l.classList.toggle('on',i>=s&&i<=e));const mid=(L[s].offsetTop+L[e].offsetTop+L[e].offsetHeight)/2;
window.scrollTo({top:Math.max(0,mid-window.innerHeight/2),behavior:'smooth'});return 'ok'}
function undim(){document.querySelector('.code')?.classList.remove('dim')}
</script>"""

def git(*a):
    return subprocess.check_output(['git', '-C', repo, *a], text=True)

def write(name, body):
    open(os.path.join(d, 'site', name + '.html'), 'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{body}{JS}')

for p in cfg['pages']:
    f = p['file']
    if 'diff' in p:
        src = git('diff', '-U2', p['diff'], '--', f); src = src[src.index('@@'):] if '@@' in src else src
        lexer, title, tag, label = DiffLexer(), f + ' (diff)', 'mod', 'existing file, change only'
    else:
        src = open(os.path.join(repo, f)).read()
        try: lexer = get_lexer_for_filename(f, stripnl=False)
        except Exception: lexer = TextLexer()
        title, tag, label = f, 'new', p.get('label', 'new file')
    lines = highlight(src, lexer, fmt).rstrip('\n').split('\n')
    rows = ''.join(f'<span class="ln"><i>{n}</i>{l}</span>' for n, l in enumerate(lines, 1))
    write(p['name'], f'<header><span class=path>{html.escape(p.get("title", title))}</span><span class="tag {tag}">{label}</span></header><div class=code>{rows}</div>')

ov = cfg.get('overview')
if ov:
    paths = ov.get('paths', [])
    status = dict(l.split('\t', 1)[::-1] for l in git('diff', '--name-status', ov['range'], '--', *paths).splitlines() if l and l[0] in 'AM')
    stats = [l.split('\t') for l in git('diff', '--numstat', ov['range'], '--', *paths).splitlines()]
    skip = lambda f: any(x in f for x in ov.get('exclude', []))
    add = [(int(a), 0, f) for a, r, f in stats if a != '-' and status.get(f) == 'A' and not skip(f)]
    mod = [(int(a), int(r), f) for a, r, f in stats if a != '-' and status.get(f) == 'M' and not skip(f)]
    li = lambda items: ''.join(f'<li><span class=n>+{a}{f" −{r}" if r else ""}</span>{html.escape(f)}</li>' for a, r, f in items)
    note = ' (' + ', '.join(ov['exclude']) + ' not counted)' if ov.get('exclude') else ''
    write('overview', f'<header><span class=path>{html.escape(cfg.get("title", "What changed"))}</span></header><div class=wrap>'
          f'<div><h2>New files: {len(add)}</h2><p class=s>{sum(a for a,_,_ in add)} lines</p><ul>{li(add)}</ul></div>'
          f'<div class=m><h2>Existing files changed: {len(mod)}</h2><p class=s>{sum(a for a,_,_ in mod)} added, {sum(r for _,r,_ in mod)} removed{note}</p><ul>{li(mod)}</ul></div></div>')
print(sorted(os.listdir(os.path.join(d, 'site'))))
