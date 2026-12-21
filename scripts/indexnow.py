"""Tells the search engines that take part in IndexNow (Bing, Yandex, Seznam,
Naver and those fed by them) which pages of tuhoravale.com changed.

    python scripts/indexnow.py            every page of the sitemap
    python scripts/indexnow.py 2026-12-21 the pages changed since that day

Run it after uploading dist/tuhoravale: the engines first ask the site for
the key file that build_site.py wrote, to check that the site is ours.
Google does not take part; it reads the sitemap on its own.
"""
import io, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "dist", "tuhoravale")
HOST = "tuhoravale.com"

since = sys.argv[1] if len(sys.argv) > 1 else ""
keys = [name[:-4] for name in os.listdir(SITE) if re.fullmatch(r"[0-9a-f]{32}\.txt", name)]
assert len(keys) == 1, "build the site first: SITE=tuhoravale python scripts/build_site.py"
sitemap = io.open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
pages = re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", sitemap)
urls = [url for url, changed in pages if changed >= since]
if not urls:
    sys.exit("no page changed since " + since)

body = json.dumps({"host": HOST, "key": keys[0], "keyLocation": "https://%s/%s.txt" % (HOST, keys[0]), "urlList": urls}).encode()
request = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(request, timeout=30) as reply:
    # 200: taken. 202: taken, the key is still to be checked.
    print("IndexNow answered %d for %d pages" % (reply.status, len(urls)))
