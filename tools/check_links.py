# Checks all internal links, images and anchors of the built site: python tools/check_links.py (after "zensical build --clean")
import glob, os, re
from html.parser import HTMLParser
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site'); R = os.path.normpath(R); pages = {}
class P(HTMLParser):
    def __init__(s): super().__init__(); s.ids = set(); s.l = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if a.get('id'): s.ids.add(a['id'])
        s.l += [a[k] for k in ('href', 'src') if a.get(k)]
for f in glob.glob(R + '/**/*.html', recursive=True):
    p = P(); p.feed(open(f, encoding='utf8').read()); pages[os.path.normpath(f)] = p
bad = n = 0
for f, p in pages.items():
    for l in p.l:
        if re.match(r'[a-z]+:|//', l): continue
        n += 1; u, _, h = l.partition('#'); u = u.split('?')[0]
        t = os.path.join(R, u[len('/immersiverpg-wiki/'):]) if u.startswith('/immersiverpg-wiki/') else os.path.join(os.path.dirname(f), u) if u else f
        t = os.path.normpath(t)
        if os.path.isdir(t): t = os.path.join(t, 'index.html')
        if not os.path.exists(t) or (h and t in pages and h not in pages[t].ids): bad += 1; print('BAD', os.path.relpath(f, R), l)
print(n, 'links,', bad, 'bad')
