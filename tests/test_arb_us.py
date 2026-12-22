from kalshi_analyzer import arb_us


def q(venue, strike, ya, na):
    return {"venue": venue, "id": f"{venue}-{strike}", "strike": strike, "yes_ask": ya, "no_ask": na}


def test_pairs_lock_only_when_no_strike_at_or_above_yes():
    kal = [q("kalshi", 100000.0, 0.40, 0.65)]
    pol = [q("pmus", 100000.0, 0.62, 0.50), q("pmus", 99000.0, 0.70, 0.30)]
    ps = arb_us.pairs(kal, pol)
    keys = {(p["yes_venue"], p["yes_strike"], p["no_venue"], p["no_strike"]) for p in ps}
    # YES Kalshi 100k + NO PMUS 100k: 1 - 0.40 - 0.50 - fees > 0
    assert ("kalshi", 100000.0, "pmus", 100000.0) in keys
    # NO at a lower strike than YES is never a lock
    assert not any(p["no_strike"] < p["yes_strike"] for p in ps)
    best = max(ps, key=lambda p: p["edge"])
    assert abs(best["edge"] - (1 - 0.40 - 0.50 - 0.07 * 0.4 * 0.6 - 0.0695 * 0.5 * 0.5)) < 1e-4
