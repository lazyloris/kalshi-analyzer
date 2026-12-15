"""Read-only probe: which crypto markets does Polymarket US list in production right now? (public API, no key)"""
import json, urllib.request, urllib.parse, collections
BASE = "https://gateway.polymarket.us"
def get(path, **q):
    url = BASE + path + ("?" + urllib.parse.urlencode(q) if q else "")
    req = urllib.request.Request(url, headers={"User-Agent": "research-script"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())
for q in ({"categories": "crypto", "closed": "false"}, {"closed": "false"}):
    try:
        d = get("/v1/markets", **q, limit=200)
    except Exception as e:
        print("ERR", q, e); continue
    ms = d.get("markets", d) if isinstance(d, dict) else d
    print(f"== {q}: {len(ms)} markets; top-level keys {list(d)[:10] if isinstance(d, dict) else 'list'}")
    if ms: print("   sample keys:", list(ms[0])[:30])
    kinds = collections.Counter()
    for m in ms:
        t = (m.get("question") or m.get("title") or m.get("slug") or "")
        if any(w in t.lower() for w in ("bitcoin", "btc", "ethereum", "eth ")):
            kinds[(m.get("marketType"), (m.get("endDate") or m.get("closeTime") or "")[:13])] += 1
            if sum(kinds.values()) <= 25: print("  ", m.get("slug"), "|", t[:90], "|", m.get("marketType"), m.get("endDate") or m.get("closeTime"))
    print("   crypto kinds:", dict(kinds))
    if ms:
        s = ms[0].get("slug")
        try: print("   book sample", s, json.dumps(get(f"/v1/markets/{s}/book"))[:400])
        except Exception as e: print("   book ERR", e)
