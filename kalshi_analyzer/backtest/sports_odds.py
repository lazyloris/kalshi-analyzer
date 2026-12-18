"""Kalshi vs Pinnacle (or Betfair Exchange closing when Pinnacle is missing), soccer (2026-12-18). Owner: "historical data before the games to relate our odds to".
python -m kalshi_analyzer.backtest.sports_odds

PRE-REGISTERED before any of this data was fetched or looked at:
  Pinnacle's CLOSING odds (from football-data.co.uk, free CSVs) are the sharpest public estimate of each outcome.
  Fair chance = 1/odds, rescaled so the outcomes add to 100% (removes Pinnacle's margin).
  Kalshi quote at about kick-off (2h15m before the game's last market closed, 1-minute candles from the sports
  test cache, spread <= 5c).
  Rule: buy YES at the Kalshi ask when fair - ask >= 3c; buy NO when bid - fair >= 3c. Taker fee, $10, hold.
  Markets: game winner (home / tie / away) and total goals over 2.5 (main leagues file only has Pinnacle O/U).
  5c and 1c thresholds shown as context.
  PASS (3c, winner and totals pooled): >= 200 bets, >= +2% per $, > 0 at 1c worse, t (by day) >= 2.5, both halves +.
Caveat: closing odds are what Pinnacle showed at kick-off; using them live would need a live odds feed.
Read-only paper research; nothing here trades.
"""
import csv
import datetime as dt
import difflib
import io
import json
import re
import unicodedata
import urllib.request
from collections import defaultdict

from .. import config as C
from ..http import get_json
from . import data as D
from . import gaps as G
from . import sports as S

K = C.KALSHI_API
OUT_JSON = C.DASHBOARD_DATA / "sports_odds.json"
OUT_MD = C.ROOT / "reports" / "sports_odds.md"
FD = "https://www.football-data.co.uk"
MAIN_DIVS = ["E0", "E1", "E2", "E3", "EC", "SC0", "SC1", "D1", "D2", "I1", "I2", "SP1", "SP2", "F1", "F2", "N1", "B1", "P1", "T1", "G1"]
NEW = ["USA", "BRA", "ARG", "MEX", "JPN", "SWE", "NOR", "DNK", "AUT", "SWZ", "POL", "ROU", "IRL", "FIN", "CHN"]
SEASONS = ["2627", "2526"]
THRESH = (0.01, 0.03, 0.05)
STOP = {"fc", "cf", "afc", "sc", "ac", "cd", "club", "de", "the", "united", "city", "real", "sporting", "fk", "sk", "if", "bk"}


def norm(name):
    s = unicodedata.normalize("NFKD", name or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    words = [w for w in s.split() if w not in STOP]
    return " ".join(words) or s.strip()


def sim(a, b):
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    if a in b or b in a:
        return 0.95
    return difflib.SequenceMatcher(None, a, b).ratio()


def fnum(row, *cols):
    for c in cols:
        v = row.get(c)
        try:
            if v not in (None, ""):
                return float(v)
        except ValueError:
            pass
    return None


def fetch_csv(url):
    req = urllib.request.Request(url, headers={"User-Agent": C.USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode("utf-8-sig", "replace"))))


def pinnacle_games():
    cached = D._load("fd_games2", None)
    if cached and cached.get("day") == dt.date.today().isoformat():
        return cached["games"]
    games, cols_seen = [], set()
    urls = [f"{FD}/mmz4281/{s}/{d}.csv" for s in SEASONS for d in MAIN_DIVS] + [f"{FD}/new/{c}.csv" for c in NEW]
    for u in urls:
        try:
            rows = fetch_csv(u)
        except Exception as e:
            D.log(f"  {u}: {e}")
            continue
        if rows:
            cols_seen |= set(rows[0].keys())
        n = 0
        for r in rows:
            try:
                day = dt.datetime.strptime(r.get("Date", ""), "%d/%m/%Y").date() if len(r.get("Date", "")) == 10 else \
                    dt.datetime.strptime(r.get("Date", ""), "%d/%m/%y").date()
            except ValueError:
                continue
            if day < dt.date.today() - dt.timedelta(days=S.DAYS + 5):
                continue
            # Sharp source order (fixed 2026-12-18 after run 1 found no Pinnacle columns in the files, before any
            # result): Pinnacle closing, else Betfair Exchange closing, else the market-average closing price.
            src = None
            for tag, cols in (("pinnacle", ("PSCH", "PSCD", "PSCA")), ("betfair", ("BFECH", "BFECD", "BFECA")),
                              ("average", ("AvgCH", "AvgCD", "AvgCA"))):
                h, d, a = (fnum(r, c) for c in cols)
                if h and d and a:
                    src = tag
                    break
            if not src:
                continue
            ou = [fnum(r, "PC>2.5"), fnum(r, "PC<2.5")]
            if not (ou[0] and ou[1]):
                ou = [fnum(r, "BFEC>2.5"), fnum(r, "BFEC<2.5")]
            if not (ou[0] and ou[1]):
                ou = [fnum(r, "AvgC>2.5"), fnum(r, "AvgC<2.5")]
            g = {"day": day.isoformat(), "home": r.get("HomeTeam") or r.get("Home"), "away": r.get("AwayTeam") or r.get("Away"),
                 "odds": [h, d, a], "ou": ou, "src": u.rsplit("/", 1)[-1], "book": src}
            games.append(g)
            n += 1
        D.log(f"  {u}: {n} games with closing odds")
    D.log(f"football-data columns seen: {sorted(cols_seen)[:80]}")
    D._save("fd_games2", {"day": dt.date.today().isoformat(), "games": games})
    return games


def kalshi_titles(series):
    """{market ticker: (event title, market yes_sub_title)} for a series' settled events."""
    name = f"sports_titles_{series}"
    cached = D._load(name, None)
    if cached is not None:
        return cached
    out, cursor = {}, None
    for _ in range(40):
        params = {"series_ticker": series, "status": "settled", "with_nested_markets": "true", "limit": 200}
        if cursor:
            params["cursor"] = cursor
        try:
            data = get_json(f"{K}/events", params, retries=5)
        except Exception as e:
            D.log(f"  events {series}: {e}")
            break
        for ev in data.get("events") or []:
            for m in ev.get("markets") or []:
                out[m["ticker"]] = [ev.get("title") or "", m.get("yes_sub_title") or m.get("subtitle") or ""]
        cursor = data.get("cursor")
        oldest = min((e.get("strike_date") or e.get("close_time") or "9" for e in data.get("events") or []), default="0")
        if not cursor or oldest[:10] < (dt.date.today() - dt.timedelta(days=S.DAYS)).isoformat():
            break
    D._save(name, out)
    return out


def split_title(t):
    t = re.split(r":", t)[0]
    parts = re.split(r"\s+(?:vs\.?|v|at|@)\s+", t, flags=re.I)
    return (parts[0].strip(), parts[1].strip()) if len(parts) == 2 else (None, None)


def match(games_by_day, day, home, away):
    best, score = None, 0.0
    for dd in (day, (dt.date.fromisoformat(day) - dt.timedelta(days=1)).isoformat(),
               (dt.date.fromisoformat(day) + dt.timedelta(days=1)).isoformat()):
        for g in games_by_day.get(dd, []):
            s1 = (sim(home, g["home"]) + sim(away, g["away"])) / 2
            s2 = (sim(home, g["away"]) + sim(away, g["home"])) / 2
            s, flip = (s1, False) if s1 >= s2 else (s2, True)
            if s > score:
                best, score = (g, flip), s
    return best if score >= 0.72 else None


def fair3(odds):
    inv = [1 / o for o in odds]
    t = sum(inv)
    return [x / t for x in inv]


def bets_for(fair, q, won_yes, ts, ev):
    out = {}
    bid, ask = q[1], q[2]
    if ask - bid > 0.05:
        return out
    for th in THRESH:
        side = "yes" if fair - ask >= th else "no" if bid - fair >= th else None
        if not side:
            continue
        price = ask if side == "yes" else round(1 - bid, 4)
        won = won_yes if side == "yes" else not won_yes
        tr, tr1 = S.make_bet(side, price, won), S.make_bet(side, price, won, 0.01)
        if tr:
            out[th] = {**tr, "ts": ts, "date": G.iso(ts), "group": G.iso(ts), "event": ev, "edge": round(abs(fair - price if side == "yes" else (1 - fair) - price), 4),
                       "pnl1": tr1["pnl"] if tr1 else tr["pnl"], "cost1": tr1["cost"] if tr1 else tr["cost"], "mins_left": 135}
    return out


def run():
    games = pinnacle_games()
    by_day = defaultdict(list)
    for g in games:
        by_day[g["day"]].append(g)
    series = [s for s in (D._load("sports_series", None) or {}).get("series") or []
              if s["sport"] == "soccer" and s["kind"] in ("winner", "totals") and not S.EXCLUDE_RE.search(s["ticker"])
              and not re.search(r"1H|2H|TEAMTOTAL", s["ticker"])]
    trades = {(k, th): [] for k in ("winner", "totals") for th in THRESH}
    matched, tried = defaultdict(int), defaultdict(int)
    calib, samples, by_src = [], [], defaultdict(list)
    for s in series:
        data = D._load(f"sports_{s['ticker']}", None)
        if not data or not data["markets"]:
            continue
        titles = kalshi_titles(s["ticker"])
        by_ev = defaultdict(list)
        for m in data["markets"].values():
            if m.get("close_time") and m.get("result") in ("yes", "no"):
                by_ev[m["event_ticker"]].append(m)
        for ev, ms in by_ev.items():
            end = max(D._ts(m["close_time"]) for m in ms)
            entry = end - 135 * 60
            title = next((titles[m["ticker"]][0] for m in ms if m["ticker"] in titles), "")
            home, away = split_title(title)
            if not home:
                continue
            tried[s["kind"]] += 1
            hit = match(by_day, G.iso(entry), home, away)
            if not hit:
                continue
            g, flip = hit
            matched[s["kind"]] += 1
            matched["book " + g.get("book", "?")] += 1
            if s["kind"] == "winner":
                f = fair3(g["odds"])
                fh, fd, fa = (f[2], f[1], f[0]) if flip else (f[0], f[1], f[2])
                for m in ms:
                    sub = (titles.get(m["ticker"]) or ["", ""])[1]
                    if re.search(r"tie|draw", sub, re.I):
                        fair = fd
                    elif sim(sub, home) >= sim(sub, away):
                        fair = fh
                    else:
                        fair = fa
                    q = S._quote_at(data["candles"].get(m["ticker"]), entry, max_age=20 * 60)
                    if not q:
                        continue
                    calib.append((fair, (q[1] + q[2]) / 2, m["result"] == "yes"))
                    samples.append(["winner", g["src"], G.iso(entry), title, sub, g["home"], g["away"], round(fair, 3),
                                    round((q[1] + q[2]) / 2, 3), m["result"]])
                    by_src[g["src"]].append((fair, (q[1] + q[2]) / 2, m["result"] == "yes"))
                    for th, tr in bets_for(fair, q, m["result"] == "yes", entry, ev).items():
                        trades[("winner", th)].append(tr)
            else:
                if not (g["ou"][0] and g["ou"][1]):
                    continue
                o = 1 / g["ou"][0]
                fair = o / (o + 1 / g["ou"][1])
                m = next((m for m in ms if S._line(m) is not None and abs(S._line(m) - 2.5) < 1e-6), None)
                if not m:
                    continue
                q = S._quote_at(data["candles"].get(m["ticker"]), entry, max_age=20 * 60)
                if not q:
                    continue
                calib.append((fair, (q[1] + q[2]) / 2, m["result"] == "yes"))
                samples.append(["totals", g["src"], G.iso(entry), title, m["ticker"], g["home"], g["away"], round(fair, 3),
                                round((q[1] + q[2]) / 2, 3), m["result"]])
                by_src[g["src"]].append((fair, (q[1] + q[2]) / 2, m["result"] == "yes"))
                for th, tr in bets_for(fair, q, m["result"] == "yes", entry, ev).items():
                    trades[("totals", th)].append(tr)
    rows = []
    for th in THRESH:
        for k in ("winner", "totals"):
            sm = S.summary(f"{k}, edge >= {round(th * 100)}c", "Kalshi price vs Pinnacle fair price at kick-off", trades[(k, th)])
            sm.pop("curve", None)
            sm["rule"], sm["band"], sm["judged"] = f"edge {round(th * 100)}c", k, False
            rows.append(sm)
    pooled = trades[("winner", 0.03)] + trades[("totals", 0.03)]
    main = S.summary("Pooled, edge >= 3c (JUDGED)", "Winner + totals together", pooled)
    main["rule"], main["band"], main["judged"] = "edge 3c", "pooled", True
    ok, text = False, f"NOT ENOUGH DATA: {main['trades']} bets (need 200)."
    if main["trades"] >= 200:
        ok = ((main["roi"] or -1) >= 0.02 and (main["roi_1c"] or -1) > 0 and (main["t"] or 0) >= 2.5
              and main["first_half"] > 0 and main["second_half"] > 0)
        text = ("PASS" if ok else "FAIL") + f": {main['trades']} bets, win rate {main['win_rate']:.1%}, {main['roi']:+.1%} per $ " \
               f"({main['roi_1c']:+.1%} at 1c worse), t {main['t']}, halves ${main['first_half']:+.2f} / ${main['second_half']:+.2f}."
    main.pop("curve", None)
    # how close Kalshi is to Pinnacle, and who was right more often (Brier score, lower = better)
    if calib:
        bk = sum((m - w) ** 2 for f, m, w in calib) / len(calib)
        bp = sum((f - w) ** 2 for f, m, w in calib) / len(calib)
        gap = sum(abs(f - m) for f, m, w in calib) / len(calib)
        note = f"{len(calib)} prices compared. Average gap Kalshi vs Pinnacle {gap * 100:.1f}c. Accuracy score (lower is better): Kalshi {bk:.4f}, Pinnacle {bp:.4f}."
    else:
        note = "No prices compared."
    note += f" Games matched: winner {matched['winner']}/{tried['winner']}, totals {matched['totals']}/{tried['totals']}."
    note += " Sharp price from: " + ", ".join(f"{k[5:]} {v}" for k, v in matched.items() if k.startswith("book ")) + "."
    sec = {"key": "soccer_pinnacle", "name": "Soccer: Kalshi vs Pinnacle (before kick-off)", "verdict": {"text": text, "pass": ok},
           "note": note, "rows": [main] + rows, "main_curve": []}
    OUT_JSON.write_text(json.dumps({"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "sections": [sec]}, indent=1))
    L = ["# Soccer: Kalshi vs Pinnacle", "", f"**{text}**", "", note, "",
         "| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t |", "|---|---|---|---|---|---|---|---|"]
    for r in sec["rows"]:
        wr = "–" if r["win_rate"] is None else f"{r['win_rate']:.1%}"
        L.append(f"| {r['name']} | {r['trades']} | {wr} | {r['avg_price'] or '–'} | {S.pct(r['roi'])} | {S.pct(r['roi_1c'])} | ${r['pnl']:+.2f} | {r['t']} |")
    L += ["", "## Check: accuracy by source file (Brier, lower = better)", "", "| File | Prices | Kalshi | Bookmaker | Avg gap |", "|---|---|---|---|---|"]
    for src, c in sorted(by_src.items(), key=lambda x: -len(x[1])):
        L.append(f"| {src} | {len(c)} | {sum((m - w) ** 2 for f, m, w in c) / len(c):.4f} | {sum((f - w) ** 2 for f, m, w in c) / len(c):.4f} | "
                 f"{sum(abs(f - m) for f, m, w in c) / len(c) * 100:.1f}c |")
    L += ["", "## Check: 40 matched examples", "", "| Kind | File | Day | Kalshi title | Market | FD home | FD away | Book fair | Kalshi mid | Result |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in samples[::max(1, len(samples) // 40)][:40]:
        L.append("| " + " | ".join(str(x) for x in r) + " |")
    OUT_MD.write_text("\n".join(L) + "\n")
    D.log(note)


if __name__ == "__main__":
    run()
