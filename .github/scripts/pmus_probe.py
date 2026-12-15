"""Read-only probe: which crypto markets does Polymarket US list in production right now? (public API, no key)"""
import json, urllib.request, urllib.parse, collections
BASE = "https://gateway.polymarket.us"
def get(path, **q):
    url = BASE + path + ("?" + urllib.parse.urlencode(q) if q else "")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-script"}), timeout=30) as r:
        return json.loads(r.read())
allm = []
for off in range(0, 2000, 200):
    ms = get("/v1/markets", categories="crypto", closed="false", limit=200, offset=off).get("markets", [])
    allm += ms
    if len(ms) < 200: break
print("crypto open markets:", len(allm), "unique slugs", len({m['slug'] for m in allm}))
groups = collections.defaultdict(list)
for m in allm:
    groups[((m.get("endDate") or "")[:16], m.get("marketType"), (m.get("title") or "")[:60])].append(m)
for k, v in sorted(groups.items()):
    print(k, len(v), "e.g.", v[0]["slug"], "| q:", (v[0].get("question") or "")[:80], "| apt:", json.dumps(v[0].get("assetPriceTerms"))[:200])
for k, v in sorted(groups.items()):
    if k[0].startswith("2026-12-1"):
        s = v[len(v)//2]["slug"]
        print("BBO", s, json.dumps(get(f"/v1/markets/{s}/bbo"))[:300])
        break
