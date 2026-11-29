#!/usr/bin/env python3
"""
BUILD_CHEAT_SHEETS.PY
=====================
Builds the "Coeus Cheat Sheet" for every game on the slate WITHOUT calling the
API. The cheat sheet is a plain list of stats and ranks, so it is assembled
straight from the free evidence packages (evidence_bootstrap/{AWAY}_{HOME}.json).
No tokens, no API key, a few seconds for the whole week.

Each sheet is saved where the full Game Breakdowns go:
    game_breakdowns/wkNN/{AWAY}_{HOME}.md      (plus an entry in that week's manifest.json)
so the Cheat Sheet button on the Games page and generate_props_report.py both
keep working. A game that already has a FULL breakdown is left alone unless you
pass --force.

USAGE (run build_evidence_package_bootstrap.py first, same as for breakdowns):
    python3 build_cheat_sheets.py                     # every game in evidence_bootstrap/manifest.json
    python3 build_cheat_sheets.py --away BAL --home HOU
    python3 build_cheat_sheets.py --dry-run           # print instead of writing
    python3 build_cheat_sheets.py --force             # also overwrite full breakdowns
    python3 build_cheat_sheets.py --no-pff            # leave out the PFF man/zone lines

The PFF lines (coverage mix, man/zone edge) only appear when private/pff/ exists
on your machine (run pff_weekly.py first); everything else needs nothing private.
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone

MARKER = "<!-- cheat-sheet-only"          # first line marker so reruns know this file is ours
STATUSES = ("out", "doubtful", "questionable")


def load_json(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def ordinal(n):
    try:
        n = int(n)
    except (TypeError, ValueError):
        return None
    if 10 <= n % 100 <= 20:
        suf = "th"
    else:
        suf = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


def vr(d, key, unit="", digits=None):
    """'222.6 pass yds/gm allowed (9th)'-style fragment pieces from a {v, r} cell. Returns (value_text, rank_text)."""
    c = (d or {}).get(key)
    if not isinstance(c, dict) or c.get("v") is None:
        return None, None
    v = c["v"]
    vt = f"{v:.{digits}f}" if digits is not None else (f"{v:g}" if isinstance(v, (int, float)) else str(v))
    return vt, ordinal(c.get("r"))


def with_rank(d, key, label, digits=None):
    vt, rk = vr(d, key, digits=digits)
    if vt is None:
        return None
    return f"{vt} {label}" + (f" ({rk})" if rk else "")


def norm(s):
    return "".join(ch for ch in (s or "").lower() if ch.isalpha())


def find_player(players, name):
    for p in players:
        if p.get("name") == name:
            return p
    n = norm(name)
    for p in players:
        if norm(p.get("name")) == n:
            return p
    return None


def starter(starters, pos, idx=0):
    rows = [s for s in starters if s.get("pos") == pos]
    return rows[idx] if len(rows) > idx else None


def depth_players(players, pos, n):
    """Top n players at a position by depth-chart rank (rank 1 first), who have played this season."""
    rows = []
    for p in players:
        dc = p.get("depth_chart") or {}
        if dc.get("pos_abb") == pos and ((p.get("season") or {}).get("games") or 0) >= 1:
            rows.append((dc.get("pos_rank") or 99, p))
    rows.sort(key=lambda x: x[0])
    return [p for _, p in rows[:n]]


def pm(player, key):
    return ((player or {}).get("season") or {}).get("m", {}).get(key)


def fmt(v, digits=1):
    if v is None:
        return None
    t = f"{float(v):.{digits}f}"
    if "." in t:
        t = t.rstrip("0").rstrip(".")
    return t


def build_pff(away, home, no_pff):
    if no_pff:
        return None
    try:
        import pff_context
        return pff_context.build(away, home)
    except Exception:
        return None


def mix_text(pff, team):
    try:
        mz = pff["coverage"][team]["defense"]["man_zone"]
        if mz and mz.get("man_pct") is not None:
            return f"coverage mix {mz['man_pct']:.1f}% man / {mz['zone_pct']:.1f}% zone, per PFF"
    except (KeyError, TypeError):
        pass
    return None


def head_to_head(away, home, week, season, div_game):
    meets = []
    for w in range(1, week):
        g = load_json(f"games/wk{w:02d}.json")
        if not g or g.get("season") != season:
            continue
        for x in g.get("games", []):
            if {x.get("away"), x.get("home")} == {away, home} and x.get("played"):
                meets.append((w, x))
    if not meets:
        return f"- No meeting between these two teams this season; {'a division matchup' if div_game else 'not a division matchup'}."
    out = []
    for w, x in meets:
        out.append(f"- Week {w}: {x['away']} {x.get('away_score')}, {x['home']} {x.get('home_score')}")
    return "\n".join(out)


def cheat_sheet(ev, week, season, no_pff=False):
    away, home = ev["game"]["away"], ev["game"]["home"]
    m = ev["matchup"]
    side = {away: "away", home: "home"}
    opp = {away: home, home: away}
    pff = build_pff(away, home, no_pff)
    L = []

    L.append("**Team**")
    for t in (away, home):
        s = m[side[t]]
        ppg = with_rank(s["team_off"], "ppg", "ppg", 1)
        papg = with_rank(s["team_def"], "ppg", "papg", 1)
        L.append(f"- {t}: {s.get('record')}, {ppg or ''}{', ' if ppg and papg else ''}{papg or ''}".rstrip(", "))

    qb_lines, rb_lines, rec_lines = [], [], []
    for t in (away, home):
        o = opp[t]
        sts = ev["threats"][side[t]]["starters"]
        pls = ev["players"][side[t]]
        od = m[side[o]]

        qb = starter(sts, "QB")
        if qb:
            p = find_player(pls, qb["name"])
            bits = []
            if qb.get("cats", {}).get("pass_yds"):
                bits.append(with_rank(qb["cats"], "pass_yds", "pass yds/gm", 1))
            elif pm(p, "pass_ypg") is not None:
                bits.append(f"{fmt(pm(p, 'pass_ypg'))} pass yds/gm")
            if pm(p, "pass_td") is not None:
                bits.append(f"{fmt(pm(p, 'pass_td'), 0)} pass TD")
            if pm(p, "int_pg") is not None:
                bits.append(f"{fmt(pm(p, 'int_pg'), 2)} INT/gm")
            qg = ((p or {}).get("season") or {}).get("games")
            if qg is not None and qg < 4:
                q25 = ((p or {}).get("season_2025") or {}).get("m", {}).get("pass_ypg")
                bits.append(f"*(only {qg} game{'s' if qg != 1 else ''} in 2026" + (f"; 2025: {fmt(q25)} pass yds/gm" if q25 is not None else "") + ")*")
            vs = with_rank(od["team_def"], "pass_ypg", "pass yds/gm allowed", 1)
            qb_lines.append(f"- {qb['name']} ({t}): {', '.join(b for b in bits if b)}" + (f" — vs. {o} pass D: {vs}" if vs else ""))

        # Backfields are committees and the snap-share starter list can miss a team's RB or pick a
        # backup, so lead with the depth chart: top two backs per team.
        backs = depth_players(pls, "RB", 2)
        if not backs:
            r0 = starter(sts, "RB")
            p0 = find_player(pls, r0["name"]) if r0 else None
            backs = [p0] if p0 else []
        for p in backs:
            gms = ((p or {}).get("season") or {}).get("games")
            bits = []
            if pm(p, "rush_ypg") is not None:
                bits.append(f"{fmt(pm(p, 'rush_ypg'))} rush yds/gm")
            if pm(p, "car_pg") is not None:
                bits.append(f"{fmt(pm(p, 'car_pg'))} carries/gm")
            if pm(p, "rec_ypg") is not None:
                bits.append(f"{fmt(pm(p, 'rec_ypg'))} rec yds/gm")
            if gms is not None and gms < 4:
                p25 = ((p or {}).get("season_2025") or {}).get("m", {}).get("rush_ypg")
                bits.append(f"*(only {gms} game{'s' if gms != 1 else ''} in 2026" + (f"; 2025: {fmt(p25)} rush yds/gm" if p25 is not None else "") + ")*")
            rank = ((p.get("depth_chart") or {}).get("pos_rank"))
            tag = f"RB{rank}" if rank else "RB"
            run_d = with_rank(od["team_def"], "rush_ypg", "rush yds/gm allowed", 1)
            to_rb = with_rank(od["def"]["RB"], "rush_ypg", "to RBs specifically", 1)
            vs = ", ".join(x for x in (run_d, to_rb) if x)
            rb_lines.append(f"- {p['name']} ({t}, {tag}): {', '.join(bits)}" + (f" — vs. {o} run D: {vs}" if vs else ""))

        for pos, idx in (("WR", 0), ("WR", 1), ("TE", 0)):
            r = starter(sts, pos, idx)
            if not r:
                continue
            p = find_player(pls, r["name"])
            bits = []
            if pm(p, "rec_ypg") is not None:
                bits.append(f"{fmt(pm(p, 'rec_ypg'))} rec yds/gm")
            if pm(p, "target_share") is not None:
                bits.append(f"{fmt(pm(p, 'target_share'))}% target share")
            vs = with_rank(od["def"][pos], "rec_ypg", f"rec yds/gm allowed", 1)
            rec_lines.append(f"- {r['name']} ({t}, {pos}): {', '.join(bits)}" + (f" — vs. {o} {pos} D: {vs}" if vs else ""))

    L += ["", "**Passing**"] + qb_lines
    L += ["", "**Rushing**"] + rb_lines
    L += ["", "**Receiving**"] + rec_lines

    L += ["", "**Team Defense**"]
    for t in (away, home):
        d = m[side[t]]
        parts = [with_rank(d["team_def"], "pass_ypg", "pass yds/gm allowed", 1),
                 with_rank(d["team_def"], "rush_ypg", "rush yds/gm allowed", 1),
                 with_rank(d["def"]["WR"], "rec_ypg", "WR rec yds/gm allowed", 1),
                 with_rank(d["def"]["TE"], "rec_ypg", "TE rec yds/gm allowed", 1),
                 mix_text(pff, t)]
        L.append(f"- {t}: " + ", ".join(x for x in parts if x))

    mz = []
    if pff:
        for e in pff.get("man_zone_matchups", []):
            lean = e.get("projected_vs_this_defense")
            dz = e.get("defense_man_zone") or {}
            if lean and dz.get("zone_pct") is not None:
                mz.append(f"- {e['offense']} offense: projected {lean['reads_as']} ({lean['difference']:+.2f} yds/target) "
                          f"vs. {e['defense']}'s {dz['zone_pct']:.1f}% zone / {dz['man_pct']:.1f}% man mix")
    if mz:
        L += ["", "**Man vs. Zone Edge (PFF)**"] + mz

    L += ["", "**Down/Distance**"]
    for t in (away, home):
        dd = ev["down_distance"][side[t]]
        ov, orank = vr(dd["offense"], "third_down_conversion_pct", digits=1)
        dv, drank = vr(dd["defense"], "third_down_pct_allowed", digits=1)
        if ov and dv:
            L.append(f"- {t} offense: {ov}% third-down conversion ({orank}); {t} defense: {dv}% allowed ({drank})")

    L += ["", "**Red Zone Play Calling**"]
    for t in (away, home):
        rz = ev["red_zone_play_calling"][side[t]]
        orun, orank = vr(rz["offense"], "red_zone_run_pct", digits=1)
        opass, prank = vr(rz["offense"], "red_zone_pass_pct", digits=1)
        drun, drank = vr(rz["defense"], "red_zone_run_pct_allowed", digits=1)
        if orun and opass:
            line = f"- {t} offense: {orun}% run / {opass}% pass ({orank} / {prank})"
            if drun:
                line += f"; {t} defense allows {drun}% run ({drank}-most)"
            L.append(line)

    L += ["", "**Head-to-head**", head_to_head(away, home, week, season, ev["game"].get("div_game"))]

    inj = [p for p in (ev.get("injuries") or {}).get("players", [])
           if p.get("team") in (away, home) and (p.get("report_status") or "").strip().lower() in STATUSES]
    if inj:
        L += ["", "**Injury report (as of build)**"]
        order = {s: i for i, s in enumerate(STATUSES)}
        inj.sort(key=lambda p: (p["team"] != away, order[(p.get("report_status") or "").strip().lower()], p.get("name", "")))
        for p in inj:
            body = p.get("report_primary_injury")
            L.append(f"- {p['team']}: {p['name']} ({p.get('position') or p.get('pos') or '?'}) — {p['report_status'].strip()}" + (f", {body}" if body else ""))

    return "\n".join(L)


def real_week_for(away, home, ev):
    target_season = int(ev["game"]["scheduled_date"].split("/")[-1])
    for wk in range(1, 23):
        g = load_json(f"games/wk{wk:02d}.json")
        if not g or g.get("season") != target_season:
            continue
        for game in g.get("games", []):
            if game.get("away") == away and game.get("home") == home:
                return wk, target_season
    return None, target_season


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--away")
    ap.add_argument("--home")
    ap.add_argument("--force", action="store_true", help="also overwrite full Game Breakdowns")
    ap.add_argument("--no-pff", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if args.away and args.home:
        pairs = [(args.away.upper(), args.home.upper())]
    else:
        man = load_json("evidence_bootstrap/manifest.json")
        if not man:
            sys.exit("FATAL: evidence_bootstrap/manifest.json not found. Run build_evidence_package_bootstrap.py first.")
        pairs = [(g["away"], g["home"]) for g in man["games"]]

    written, skipped, manifests = [], [], {}
    for away, home in pairs:
        ev = load_json(f"evidence_bootstrap/{away}_{home}.json")
        if ev is None:
            print(f"  skip {away}@{home}: evidence_bootstrap/{away}_{home}.json not found")
            continue
        week, season = real_week_for(away, home, ev)
        if week is None:
            print(f"  skip {away}@{home}: not found in games/wkNN.json")
            continue
        out_dir = f"game_breakdowns/wk{week:02d}"
        path = f"{out_dir}/{away}_{home}.md"
        if os.path.exists(path) and not args.force:
            first = open(path).read(400)
            if MARKER not in first:
                skipped.append(f"{away}@{home}")
                continue
        text = (f"# {away} @ {home} — Cheat Sheet\n"
                f"{MARKER}: built from Football Intel data by build_cheat_sheets.py; no AI-written breakdown for this game -->\n\n"
                f"### COEUS CHEAT SHEET\n\n" + cheat_sheet(ev, week, season, args.no_pff) + "\n")
        if args.dry_run:
            print(text)
            continue
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w") as f:
            f.write(text)
        manifests.setdefault(out_dir, {})[f"{away}_{home}"] = {
            "away": away, "home": home, "season": season, "week": week,
            "generated_at": datetime.now(timezone.utc).isoformat(), "cheat_sheet_only": True}
        written.append(f"{away}@{home}")

    for out_dir, games in manifests.items():
        mp = f"{out_dir}/manifest.json"
        man = load_json(mp) or {"games": {}}
        man.setdefault("games", {}).update(games)
        with open(mp, "w") as f:
            json.dump(man, f, indent=2)

    print(f"\nCheat sheets written: {len(written)}" + (f" ({', '.join(written)})" if written else ""))
    if skipped:
        print(f"Left alone (full breakdown already exists; use --force to replace): {', '.join(skipped)}")
    if not args.dry_run and written:
        print("Next: git add game_breakdowns; commit; push")


if __name__ == "__main__":
    main()
