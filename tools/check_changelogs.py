"""Compares every changelog in changelogs/ with its page in site/, word by word.

Usage: python -X utf8 tools/check_changelogs.py [folder] (after "zensical build --clean")
"""
import difflib, html, pathlib, re, sys

from changelog_pages import ROOT, SRC, find, read

sys.stdout.reconfigure(encoding='utf-8')
W = lambda s: re.findall(r'[A-Za-z0-9_]+', s)
strip = lambda s: html.unescape(re.sub(r'<[^>]+>', ' ', s))
# headings that look different on the page
KNOWN = r'(CHANGES|FIXES|TECHNICAL|ConfigChanges|(Added|Updated|Removed) Mods|Resource Packs|KubeJS Scripts|Data Packs|FTB Quests|Server Client|Server|Client|Client only|Client Only|Added|Removed|Updated Texture Packs| )+'


def missing(path, page, heading):
    """Returns the number of words of a changelog and the parts of it that are not on the page."""
    t = '\n'.join(read(path).split('\n')[2 if path.suffix == '.txt' else 1:])
    if path.suffix == '.md': t = re.sub(r'\]\([^)]*\)', ']', strip(t))
    h = page.read_text(encoding='utf-8'); h = h[h.index('<article'):h.index('</article>')]
    h = re.sub(r'<svg.*?</svg>', '', h, flags=re.S)
    parts = re.split(r'<h2[^>]*>([^<]*)', h); sec = parts[parts.index(heading) + 1]
    a, b = W(t), W(strip(re.sub(r'<a class="headerlink".*?</a>', '', sec)))
    miss = [' '.join(a[o[1]:o[2]]) for o in difflib.SequenceMatcher(None, a, b, False).get_opcodes() if o[0] in ('delete', 'replace')]
    return len(a), [x for x in miss if not re.fullmatch(KNOWN, x)]


def main():
    src = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SRC
    site = ROOT / 'site/help/changelogs'
    todo = [(p, site / ('v' + v.replace('.', '-')) / 'index.html', p.stem) for v, _, p in find(src)]
    coming = site / 'next/index.html'  # not there after a build with --release
    if (src / 'next.md').exists() and coming.exists(): todo.append((src / 'next.md', coming, 'Changes so far'))
    bad = 0
    for path, page, heading in todo:
        n, miss = missing(path, page, heading); bad += len(miss)
        print(path.name, n, 'words, missing:', miss[:8])
    print('total missing', bad)
    sys.exit(bool(bad))


if __name__ == '__main__': main()
