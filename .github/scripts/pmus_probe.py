import json, urllib.request, urllib.parse, collections
BASE = "https://gateway.polymarket.us"
def get(path, **q):
    url = BASE + path + ("?" + urllib.parse.urlencode(q) if q else "")
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-script"}), timeout=30) as r:
        return json.loads(r.read())
allm = []
for off in range(0, 3000, 200):
    ms = get("/v1/markets", categories="crypto", closed="false", limit=200, offset=off).get("markets", [])
    allm += ms
    if len(ms) < 200: break
ab = [m for m in allm if (m.get("assetPriceTerms") or {}).get("marketType") == "ASSET_PRICE_MARKET_TYPE_ABOVE_BELOW"]
c = collections.Counter(((m["assetPriceTerms"]["asset"]["symbol"]), m["assetPriceTerms"].get("horizon"), m["assetPriceTerms"].get("windowEnd")) for m in ab)
for k, v in sorted(c.items()): print("AB", k, v)
btc = [m for m in ab if m["assetPriceTerms"]["asset"]["symbol"] == "btc"]
m = btc[len(btc)//2]
print("FULL", json.dumps({k: m[k] for k in m if k not in ("description",)})[:2500])
print("BOOK", json.dumps(get(f"/v1/markets/{m['slug']}/book"))[:1200])
print("BBO", json.dumps(get(f"/v1/markets/{m['slug']}/bbo"))[:800])
