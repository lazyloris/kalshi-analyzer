"""Real-time goal clock for soccer backtests (2026-12-23).

Why: ESPN gives goal MINUTES, not times. Turning minutes into times (kick-off + minute + half-time) runs a few
minutes off per game (stoppage time, late kick-offs). Two biases follow:
  - counting a goal before it really happened = look-ahead (fake wins, the 12-18 problem);
  - buying "later to be safe" while counting only earlier goals drops every sample where a goal landed in the gap
    (the price already shows it, so the bet gets filtered out). That leaves games with fewer goals: fake wins on
    "no more goals" bets. Seen on 12-23: 49% vs a 32% real base rate.
Fix: find each goal's real time from the Kalshi price itself. The scoring team's win price jumps up and the other
team's drops at the moment the market learns of the goal. A bettor watching the game knows it at that moment too.
"""
from . import sports as S
from . import sports_scores as SC

SEARCH = (-300, 900)      # look for the jump from 5 min before to 15 min after the minute-based estimate
MIN_JUMP = 0.04


def _mids(cs):
    return sorted((c[0], (c[1] + c[2]) / 2) for c in cs or [] if c[1] is not None and c[2] is not None and 0 < c[1] <= c[2] < 1)


def _at(series, ts, max_age=180):
    best = None
    for t, v in series:
        if t > ts:
            break
        if t >= ts - max_age:
            best = v
    return best


def _totals_jump(totals, k, lo, hi):
    """Time the 'over k+0.5 goals' market jumped to ~certain inside [lo, hi] (the (k+1)th goal), else None.
    Needed when a goal barely moves the win prices (e.g. a third goal at 2-0)."""
    for m, cand in totals:
        line = S._line(m)
        if line is None or abs(line - (k + 0.5)) > 1e-6:
            continue
        ser = _mids(cand.get(m["ticker"]))
        for t, v in ser:
            if lo <= t <= hi and v >= 0.9:
                b = _at(ser, t - 120)
                if b is not None and b < 0.75:
                    return t
    return None


def align_goals(g, mk, cand, totals=()):
    """[(team, aligned ts or None, (lo, hi) search window)] for each ESPN goal, in order.
    totals: [(market, candles)] for the game's total-goals markets (a second way to time a goal)."""
    out = []
    ser = {r: _mids(cand.get(mk[r]["ticker"])) for r in ("home", "away") if r in mk}
    for mnt, team in g["goals"]:
        e = SC.clock_ts(g["kickoff"], mnt)
        lo, hi = e + SEARCH[0], e + SEARCH[1]
        other = "away" if team == "home" else "home"
        k = len(out)                       # goals before this one
        if team not in ser or other not in ser:
            out.append((team, _totals_jump(totals, k, lo, hi), (lo, hi)))
            continue
        moves = []
        for t, v in ser[team]:
            if not lo <= t <= hi:
                continue
            b1, b2 = _at(ser[team], t - 120), _at(ser[other], t - 120)
            a2 = _at(ser[other], t, 120)
            if b1 is None or b2 is None or a2 is None:
                continue
            moves.append((t, (v - b1) + (b2 - a2)))
        top = max((m for _, m in moves), default=0)
        if top < MIN_JUMP:
            out.append((team, _totals_jump(totals, k, lo, hi), (lo, hi)))
            continue
        t_goal = next(t for t, m in moves if m >= max(MIN_JUMP, 0.6 * top))
        out.append((team, t_goal, (lo, hi)))
    return out


def state_at(aligned, t, quiet_s=0):
    """Score known to a bettor at time t, or None when the timing of a PAST goal is too close to t to be sure.
    Never looks at goals after t (dropping a sample because a goal is about to happen is look-ahead).
    A goal counts once its price jump is >= 60 s old. A goal with no clear jump counts only from 15 min after its
    minute-based estimate (late on purpose: the price may know it before we do, never the other way round).
    quiet_s: also None if a counted goal came in the last quiet_s seconds."""
    sc = {"home": 0, "away": 0}
    last = None
    for team, ts, (lo, hi) in aligned:
        known = hi if ts is None else ts + 60
        if ts is not None and t - 60 < ts <= t:
            return None
        if known <= t:
            sc[team] += 1
            last = max(last or 0, known)
    if quiet_s and last is not None and t - last < quiet_s:
        return None
    return sc, last


def offsets(aligned, g):
    """Aligned minus minute-based estimate, in seconds, for the report."""
    out = []
    for (team, ts, _), (mnt, _) in zip(aligned, g["goals"]):
        if ts is not None:
            out.append(ts - SC.clock_ts(g["kickoff"], mnt))
    return out


def is_home(sub, home, away):
    """Which side a Kalshi team name is. An exact name match wins over a partial one ("Paris FC" vs "Paris Saint-Germain"
    both contain "paris")."""
    from .sports_odds import norm, sim
    n = norm(sub)
    if n == norm(home) and n != norm(away):
        return True
    if n == norm(away) and n != norm(home):
        return False
    return sim(sub, home) >= sim(sub, away)
