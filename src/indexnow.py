"""Tells Bing (and every other IndexNow engine) which pages changed.

    python3 src/indexnow.py            # submits every <loc> in sitemap.xml
    python3 src/indexnow.py URL ...    # submits just those URLs

Runs automatically after each push via .github/workflows/indexnow.yml. The key lives in
<key>.txt at the repo root and is served from the site root; IndexNow fetches it once to
prove the submission came from the site's owner. Standard library only, no installs."""
import json, re, sys, time, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = 'sorenford.com'
KEY = next((p.stem for p in ROOT.glob('*.txt') if re.fullmatch(r'[0-9a-f]{32}', p.stem)), None)
if not KEY:
    sys.exit('indexnow: no <32 hex chars>.txt key file at the repo root')

def sitemap_urls():
    xml = (ROOT / 'sitemap.xml').read_text()
    return re.findall(r'<loc>\s*(.*?)\s*</loc>', xml)

def wait_for_key(tries=24, pause=10):
    """Vercel deploys a little after the push lands. Poll until the key file is live."""
    url = f'https://{HOST}/{KEY}.txt'
    for _ in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=15) as r:
                if r.read().decode().strip() == KEY:
                    return True
        except (urllib.error.URLError, OSError):
            pass
        time.sleep(pause)
    return False

def submit(urls):
    body = json.dumps({'host': HOST, 'key': KEY, 'keyLocation': f'https://{HOST}/{KEY}.txt', 'urlList': urls}).encode()
    req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                                 headers={'Content-Type': 'application/json; charset=utf-8'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

if __name__ == '__main__':
    urls = sys.argv[1:] or sitemap_urls()
    if not wait_for_key():
        sys.exit(f'indexnow: https://{HOST}/{KEY}.txt is not live yet, nothing submitted')
    status = submit(urls)
    ok = status in (200, 202)
    print(f'indexnow: {status} for {len(urls)} url(s)' + ('' if ok else '  (not accepted)'))
    for u in urls:
        print('  ' + u)
    sys.exit(0 if ok else 1)
