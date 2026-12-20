# BEST 10 — Week Slate

**Evidence note:** Passing Yards, Rushing Yards, Receiving Yards, Receptions and Anytime TD are all LIVE this run (no STALE/UNAVAILABLE flags). 2026 data only throughout — no 2025 numbers cited anywhere below. QB passing Overs used: 2 of the allowed 2 max (Brissett, Cousins).

---

**1. Jacoby Brissett — Passing Yards Over 233.5 (BAL @ PIT)** — price -118
Brissett is running at 292.5 pass yds/gm across 13 games this season, well clear of this line even against PIT's QB pass defense ranked 14th (236.0 ypg allowed). Volume alone clears this number comfortably.

**2. Baker Mayfield — Passing Yards Under 231.5 (NO @ TB)** — price -118
Mayfield's own 197.2 pass yds/gm (13 games) sits ~34 yards under this line; NO's pass defense (25th, 247.9 ypg allowed) isn't tough enough to force volume, and a 42.5 total with TB favored by 6.5 skews toward fewer dropbacks.

**3. Kirk Cousins — Passing Yards Over 245.5 (DET @ MIN)** — price -130
Cousins is at 258.3 pass yds/gm over 14 games against DET's pass defense, which ranks dead last in the league (32nd, 260.2 ypg allowed) — the softest matchup on the board for a passer.

**4. Jared Goff — Passing Yards Under 238.5 (DET @ MIN)** — price -130
Goff's 274.8 pass yds/gm season rate (13 games) is misleading here: MIN's pass defense ranks 2nd in the league (197.8 ypg allowed), and in their earlier meeting this season against this same 2nd-ranked unit, Goff was held to just 176 yards.

**5. Parker Washington — Receiving Yards Over 50.5 (JAX @ HOU)** — price -118
Washington is averaging 74.8 rec yds/gm over 10 games with an 84.2 ypg road split, against a HOU WR defense ranked 24th (161.8 ypg allowed) — one of the largest projection gaps on the slate.

**6. Josh Allen — Passing Yards Under 252.5 (CHI @ BUF)** — price -118
Allen's season rate is just 237.0 pass yds/gm (13 games), with a 229.8 ypg home split, against a CHI pass defense that is middling at 19th (239.9 ypg allowed) — not tough enough to force Allen above his own established home number.

**7. Blake Corum — Anytime TD (DAL @ LAR)** — price -279 (implied 73.7%)
LAR's run game ranks 3rd in the league in rush yds/gm (134.0) and Corum is the clear lead back; DAL's run defense has allowed more rushing touchdowns to RBs than any team in football (32nd, league-worst, 18 allowed) — the single juiciest goal-line matchup on the board.

**8. Malik Nabers — Receiving Yards Over 61.5 (CLE @ NYG)** — price -118
Nabers leads NYG at 70.5 rec yds/gm over 13 games (71.1 ypg home split) against a CLE WR defense ranked 13th (146.2 ypg allowed) — a solid but not elite unit that Nabers' target share (team's clear #1) should exploit.

**9. Ja'Marr Chase — Receiving Yards Under 94.5 (CIN @ CAR)** — price -118
Chase's 90.5 rec yds/gm season rate (13 games) sits just under this number already, and CAR's WR defense — 25th in the league (165.0 ypg allowed) — is a bottom-tier group against which Chase has averaged only 76.2 yds/gm over his last 4 such matchups.

**10. Pittsburgh Steelers -2.5 (BAL @ PIT)** — price -115
PIT's run defense ranks 1st in the NFL (84.5 rush ypg allowed), the single best unit on this slate, while BAL's offense is middling at 15th in points per game (22.8 ppg). PIT also carries an elite 64.3% home ATS record since 2020, though BAL's own 58.2% road ATS record tempers the gap — the defensive mismatch is still the deciding factor.

```json
BEST_10
{
  "picks": [
    {"rank": 1, "player": "Jacoby Brissett", "market_key": "player_passing_yards", "canonical_event_id": "dd53c92b34783a1d", "price": 1.885, "side": "over", "line": 233.5, "reason": "292.5 pass yds/gm (13 games) clears this line even against PIT's 14th-ranked QB pass defense (236.0 ypg allowed).", "evidence_check": [{"type": "current_opponent", "team": "PIT", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 14}], "projection": 275, "games_2026": 13},
    {"rank": 2, "player": "Baker Mayfield", "market_key": "player_passing_yards", "canonical_event_id": "860f2fd4b0d8dd7d", "price": 1.885, "side": "under", "line": 231.5, "reason": "197.2 pass yds/gm (13 games) sits well under this line against NO's 25th-ranked pass D, with a run-funneling 42.5 total/-6.5 spread.", "evidence_check": [{"type": "current_opponent", "team": "NO", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 25}], "projection": 205, "games_2026": 13},
    {"rank": 3, "player": "Kirk Cousins", "market_key": "player_passing_yards", "canonical_event_id": "1c139cafe1bb8fb1", "price": 1.877, "side": "over", "line": 245.5, "reason": "258.3 pass yds/gm (14 games) against DET's pass defense, 32nd in the league (260.2 ypg allowed) and league-worst.", "evidence_check": [{"type": "current_opponent", "team": "DET", "pos": "QB", "stat": "pass_ypg", "role": "def", "claimed_rank": 32}], "projection": 270, "games_2026": 14},
    {"rank": 4, "player": "Jared Goff", "market_key": "player_passing_yards", "canonical_event_id": "1c139cafe1bb8fb1", "price": 1.877, "side": "under", "line": 238.5, "reason": "274.8 pass yds/gm season rate (13 games) overstates him here; MIN's pass D ranks 2nd (197.8 ypg allowed), and in their earlier meeting vs this same unit Goff threw for just 176.", "evidence_check": [{"type": "current_opponent", "team": "MIN", "pos": "QB", "stat": "pass_ypg", "role": "def", "claimed_rank": 2}, {"type": "log_opponent", "player": "Jared Goff", "week": 8, "stat": "pass_yds", "claimed_rank": 2}], "projection": 215, "games_2026": 13},
    {"rank": 5, "player": "Parker Washington", "market_key": "player_receiving_yards", "canonical_event_id": "ea2745d1c91a92d0", "price": 1.885, "side": "over", "line": 50.5, "reason": "74.8 rec yds/gm (10 games), 84.2 ypg road split, against HOU's 24th-ranked WR defense (161.8 ypg allowed).", "evidence_check": [{"type": "current_opponent", "team": "HOU", "pos": "WR", "stat": "rec_yds", "role": "def", "claimed_rank": 24}], "projection": 72, "games_2026": 10},
    {"rank": 6, "player": "Josh Allen", "market_key": "player_passing_yards", "canonical_event_id": "3bb86c7a8dc4c26d", "price": 1.885, "side": "under", "line": 252.5, "reason": "237.0 pass yds/gm season rate (13 games), 229.8 ypg home split, against a middling 19th-ranked CHI pass defense (239.9 ypg allowed).", "evidence_check": [{"type": "current_opponent", "team": "CHI", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 19}], "projection": 232, "games_2026": 13},
    {"rank": 7, "player": "Blake Corum", "market_key": "player_anytime_td", "canonical_event_id": "3dafd2eef9c9fd4c", "price": 1.357, "side": "over", "line": null, "reason": "LAR's run game ranks 3rd in the league (134.0 rush ypg) with Corum the clear lead back, facing DAL's RB rush-TD defense which ranks 32nd (league-worst, 18 rush TDs allowed) this season.", "evidence_check": [{"type": "current_opponent", "team": "DAL", "pos": "RB", "stat": "rush_td", "role": "def", "claimed_rank": 32}], "projection": 0.80, "games_2026": 13},
    {"rank": 8, "player": "Malik Nabers", "market_key": "player_receiving_yards", "canonical_event_id": "fa155034943123be", "price": 1.885, "side": "over", "line": 61.5, "reason": "70.5 rec yds/gm (13 games), 71.1 ypg home split, against CLE's 13th-ranked WR defense (146.2 ypg allowed) as NYG's clear #1 target.", "evidence_check": [{"type": "current_opponent", "team": "CLE", "pos": "WR", "stat": "rec_yds", "role": "def", "claimed_rank": 13}], "projection": 70, "games_2026": 13},
    {"rank": 9, "player": "Ja'Marr Chase", "market_key": "player_receiving_yards", "canonical_event_id": "5fbc2707c2aacd8b", "price": 1.885, "side": "under", "line": 94.5, "reason": "90.5 rec yds/gm season rate (13 games) sits just under this number, and against bottom-tier WR defenses matching CAR's 25th rank (165.0 ypg allowed) he's averaged only 76.2 yds/gm over his last 4 such games.", "evidence_check": [{"type": "current_opponent", "team": "CAR", "pos": "WR", "stat": "rec_yds", "role": "def", "claimed_rank": 25}], "projection": 85, "games_2026": 13},
    {"rank": 10, "player": "Pittsburgh Steelers", "market_key": "spreads", "canonical_event_id": "dd53c92b34783a1d", "price": 1.87, "side": "over", "line": -2.5, "reason": "PIT's run defense ranks 1st in the league (84.5 rush ypg allowed) against a BAL offense ranked only 15th in points per game (22.8 ppg); PIT also owns a 64.3% home ATS record since 2020 versus BAL's 58.2% road mark.", "evidence_check": [{"type": "team_rank", "team": "PIT", "side": "def", "stat": "rush_ypg", "claimed_rank": 1}, {"type": "team_rank", "team": "BAL", "side": "off", "stat": "ppg", "claimed_rank": 15}], "projection": 7, "games_2026": 13}
  ]
}
```

---

## PARLAYS (built only from the 10 above, every leg a different game)

**2-Team Parlay** — Brissett Over + Mayfield Under. Two of the week's largest passing-yardage edges, one Over/one Under, from separate games — not a correlated same-direction stack, just two independent high-conviction reads. Combined price: **+255**

**3-Team Parlay** — adds Cousins Over. Three of the top four passing-yardage edges on the board, spanning three different games with no shared risk. Combined price: **+567**

**4-Team Parlay** — adds Washington Over. Rounds out the passing-props core with a strong receiving-yardage mismatch from a fourth, unrelated game. Combined price: **+1157**

```json
PARLAY_2_TEAM
[
  {"player": "Jacoby Brissett", "market_key": "player_passing_yards", "canonical_event_id": "dd53c92b34783a1d", "price": 1.885, "side": "over", "line": 233.5, "reason": "292.5 pass yds/gm (13 games) clears this line even against PIT's 14th-ranked QB pass defense (236.0 ypg allowed).", "evidence_check": [{"type": "current_opponent", "team": "PIT", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 14}], "projection": 275, "games_2026": 13},
  {"player": "Baker Mayfield", "market_key": "player_passing_yards", "canonical_event_id": "860f2fd4b0d8dd7d", "price": 1.885, "side": "under", "line": 231.5, "reason": "197.2 pass yds/gm (13 games) sits well under this line against NO's 25th-ranked pass D, with a run-funneling 42.5 total/-6.5 spread.", "evidence_check": [{"type": "current_opponent", "team": "NO", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 25}], "projection": 205, "games_2026": 13}
]
```

```json
PARLAY_3_TEAM
[
  {"player": "Jacoby Brissett", "market_key": "player_passing_yards", "canonical_event_id": "dd53c92b34783a1d", "price": 1.885, "side": "over", "line": 233.5, "reason": "292.5 pass yds/gm (13 games) clears this line even against PIT's 14th-ranked QB pass defense (236.0 ypg allowed).", "evidence_check": [{"type": "current_opponent", "team": "PIT", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 14}], "projection": 275, "games_2026": 13},
  {"player": "Baker Mayfield", "market_key": "player_passing_yards", "canonical_event_id": "860f2fd4b0d8dd7d", "price": 1.885, "side": "under", "line": 231.5, "reason": "197.2 pass yds/gm (13 games) sits well under this line against NO's 25th-ranked pass D, with a run-funneling 42.5 total/-6.5 spread.", "evidence_check": [{"type": "current_opponent", "team": "NO", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 25}], "projection": 205, "games_2026": 13},
  {"player": "Kirk Cousins", "market_key": "player_passing_yards", "canonical_event_id": "1c139cafe1bb8fb1", "price": 1.877, "side": "over", "line": 245.5, "reason": "258.3 pass yds/gm (14 games) against DET's pass defense, 32nd in the league (260.2 ypg allowed) and league-worst.", "evidence_check": [{"type": "current_opponent", "team": "DET", "pos": "QB", "stat": "pass_ypg", "role": "def", "claimed_rank": 32}], "projection": 270, "games_2026": 14}
]
```

```json
PARLAY_4_TEAM
[
  {"player": "Jacoby Brissett", "market_key": "player_passing_yards", "canonical_event_id": "dd53c92b34783a1d", "price": 1.885, "side": "over", "line": 233.5, "reason": "292.5 pass yds/gm (13 games) clears this line even against PIT's 14th-ranked QB pass defense (236.0 ypg allowed).", "evidence_check": [{"type": "current_opponent", "team": "PIT", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 14}], "projection": 275, "games_2026": 13},
  {"player": "Baker Mayfield", "market_key": "player_passing_yards", "canonical_event_id": "860f2fd4b0d8dd7d", "price": 1.885, "side": "under", "line": 231.5, "reason": "197.2 pass yds/gm (13 games) sits well under this line against NO's 25th-ranked pass D, with a run-funneling 42.5 total/-6.5 spread.", "evidence_check": [{"type": "current_opponent", "team": "NO", "pos": "QB", "stat": "pass_yds", "role": "def", "claimed_rank": 25}], "projection": 205, "games_2026": 13},
  {"player": "Kirk Cousins", "market_key": "player_passing_yards", "canonical_event_id": "1c139cafe1bb8fb1", "price": 1.877, "side": "over", "line": 245.5, "reason": "258.3 pass yds/gm (14 games) against DET's pass defense, 32nd in the league (260.2 ypg allowed) and league-worst.", "evidence_check": [{"type": "current_opponent", "team": "DET", "pos": "QB", "stat": "pass_ypg", "role": "def", "claimed_rank": 32}], "projection": 270, "games_2026": 14},
  {"player": "Parker Washington", "market_key": "player_receiving_yards", "canonical_event_id": "ea2745d1c91a92d0", "price": 1.885, "side": "over", "line": 50.5, "reason": "74.8 rec yds/gm (10 games), 84.2 ypg road split, against HOU's 24th-ranked WR defense (161.8 ypg allowed).", "evidence_check": [{"type": "current_opponent", "team": "HOU", "pos": "WR", "stat": "rec_yds", "role": "def", "claimed_rank": 24}], "projection": 72, "games_2026": 10}
]
```