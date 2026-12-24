# Adds a version tag to every local stylesheet and script link in the site's pages, e.g. site.css?v=3fa9c1d2.
# The tag is a hash of the file's content, so it changes only when the file changes. Browsers keep these
# files for ten minutes; without the tag a returning visitor can get a new page drawn with an old stylesheet.
#
#   python3 stamp.py        (also run automatically at the end of python3 ui-kit-src/build.py)
import hashlib, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGES = ['index.html', 'yanik/index.html', 'yanikmasasi/index.html', 'ui-kit/index.html',
         'gizlilik/index.html', 'kullanim-kosullari/index.html']
LINK = re.compile(r'(?P<attr>href|src)="(?P<url>(?!https?:|//)[^"?#]+\.(?:css|js))(?:\?v=[0-9a-f]+)?"')

def stamp(page):
    path = os.path.join(ROOT, page)
    if not os.path.exists(path):
        return 0
    html = open(path, encoding='utf-8').read()
    count = 0
    def tag(m):
        nonlocal count
        url = m.group('url')
        target = os.path.join(ROOT, url.lstrip('/')) if url.startswith('/') else os.path.join(os.path.dirname(path), url)
        if not os.path.exists(target):
            return m.group(0)
        digest = hashlib.md5(open(target, 'rb').read()).hexdigest()[:8]
        count += 1
        return f'{m.group("attr")}="{url}?v={digest}"'
    new = LINK.sub(tag, html)
    if new != html:
        open(path, 'w', encoding='utf-8').write(new)
    return count

if __name__ == '__main__':
    for page in PAGES:
        print(f'{page}: {stamp(page)} links tagged')
