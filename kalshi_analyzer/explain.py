"""Plain-English reason each settled trade won or lost, plus a short cause tag for stats."""
from .model import distance_to_edge


def _fmt(v, unit):
    if unit == "$":
        return f"${v:,}" if isinstance(v, int) else f"${v:,.2f}"
    return f"{v:g}{unit}"


def explain(t):
    side, bracket, unit = t["side"].upper(), t["bracket"], t.get("unit", "F")
    p, price = float(t["model_p"]), float(t["price"])
    won = t["won"] == "1"
    head = f"{'Won' if won else 'Lost'} {side} on {bracket}. Model {p:.0%} vs price {price:.0%}."
    if str(t.get("strategy_version", "")).startswith("btc-fav"):
        cause = "favorite_held" if won else "favorite_lost"
        return cause, head + (" The favorite held, as the rule expects." if won
                              else " The favorite lost. One loss here costs several wins.")
    if t.get("book") == "trending" or t.get("forecast") in (None, ""):
        cause = "longshot_held" if won else "longshot_hit"
        if t.get("actual") not in (None, "") and t.get("strike_type") in ("greater", "less"):
            return cause, head + _longshot_story(t, won, price)
        return cause, head + (" The long shot missed, as the rule expects." if won
                              else " The long shot came in. One of these wipes out several small wins.")
    if t.get("actual") in (None, ""):
        return "unknown_actual", head + " Final value not reported, so the reason can't be measured."

    f, a, sigma = float(t["forecast"]), float(t["actual"]), float(t["sigma"])
    err = a - f
    z = abs(err) / sigma if sigma else 0
    landed = "landed in" if t["result"] == "yes" else "missed"
    word = "Forecast" if unit == "F" else "Price at entry"
    sign = "+" if err >= 0 else "-"
    body = f" {word} {_fmt(f, unit)}, actual {_fmt(a, unit)} ({sign}{_fmt(abs(err), unit)}, {z:.1f} sigma). It {landed} {bracket}."
    edge = distance_to_edge(t["strike_type"], _n(t["floor"]), _n(t["cap"]), a)
    close = edge is not None and sigma and edge / sigma <= 0.4

    if won:
        if z <= 1:
            cause, why = "forecast_right", " The model was close and the market had it priced wrong."
        else:
            cause, why = "lucky", " Won despite a big miss, so count this as luck, not skill."
    else:
        if z > 1.5:
            cause, why = "forecast_miss", " Unusually large move or forecast error. If it repeats, widen sigma or add a bias."
        elif close:
            cause, why = "close_call", f" Missed by {_fmt(edge, unit)} at the bracket edge: normal noise."
        else:
            cause, why = "market_smarter", " The miss was ordinary but the market price was closer. The market may know more."
    return cause, head + body + why


def _longshot_story(t, won, price):
    """Above/below-strike long shots (crypto upside NO): where the price ended vs the strike, and
    how far it had to move from where it stood when we bought (spot at entry is stored in
    'distance' as strike minus spot, estimated from Kalshi's own ladder)."""
    name, unit = t.get("city") or "The price", t.get("unit", "$")
    above = t["strike_type"] == "greater"
    strike = float(t["floor"] if above else t["cap"])
    if abs(strike - round(strike)) < 0.02:   # Kalshi stores ">$53,500" as floor 53499.99
        strike = round(strike)
    a = float(t["actual"])
    gap = a - strike                      # > 0 means it finished above the strike
    gap_pct = abs(gap) / strike
    where = "above" if gap > 0 else "below"
    pct = f"{gap_pct:.2%}" if gap_pct < 0.001 else f"{gap_pct:.1%}"
    out = f" {name} settled at {_fmt(a, unit)}, {_fmt(round(abs(gap), 2), unit)} ({pct}) {where} the {_fmt(round(strike), unit)} strike."
    d = _n(t.get("distance"))
    if d is not None:
        spot = strike - d
        need = (strike - spot) / spot
        moved = (a - spot) / spot
        hours = _n(t.get("lead_hours"))
        when = f" ({hours:.0f}h before the close)" if hours else ""
        out += (f" When we bought{when} it was near {_fmt(round(spot), unit)}, "
                f"so it needed a {need:+.1%} move to reach the strike; it moved {moved:+.1%}.")
    if won:
        return out + " The long shot missed, as the rule expects."
    wins = price / (1 - price) if price < 1 else 0
    near = " A near miss: it cleared the strike by a hair." if gap_pct < 0.002 else ""
    return out + near + f" One loss like this costs about {wins:.0f} wins at this price."


def _n(v):
    return None if v in (None, "") else float(v)
