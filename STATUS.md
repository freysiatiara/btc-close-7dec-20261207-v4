# STATUS — Bitcoin Closing Price on 7 December (v4 evolution)

- Slug: `u-shino-bitcoin-closing-price-on-7-december-ce99d0a2`
- Sponsor: Shino. Pot $2, paid top 7 (#1 $1, #2–3 $0.30, #4–7 $0.10). Entry fee: none.
- Deadline: 2026-12-07T10:20:00Z (17:20 WIB 7 Dec). Rounds: 3. R1 cutoff 2026-12-06T08:59:34Z, R2 cutoff 2026-12-06T21:39:47Z (04:39 WIB 7 Dec), final 2026-12-07T10:20:00Z.
- Repo: https://github.com/freysiatiara/btc-close-7dec-20261207-v4
- Entry title (proposed, ≤200 chars): "Bitcoin closes at 48350 on 7 December"

## Live lock check (2026-12-07 ~14:37 WIB, via mfget.sh)

- Detail endpoint: fee null, pot $2, prizeBands top 7, deadline 2026-12-07T10:20:00Z.
- Rounds endpoint: judged 2 of 3; v3 `01a24cfa` R2 #577/2400, 0.478364; v1 `01a24808` R1 #1440/2014, 0.441462.
- Board: blind, metrics withheld — no live ranks visible. Paid zone is top 7; our best revealed rank #577 is 570 ranks outside it.
- Final-entry: rule Force_Last, final at deadline.
- STATUS: [OPEN - PUSH ROUND V4] — no lock; v3 far outside the paid zone.

## Best Version So Far (v3, standing scored entry)

`01a24cfa-007f-7672-8e99-77abea7250c1`, R2 #577, 0.478364: "Bitcoin closes at $47,314 on 7 December. Short covering accelerates past $46,000 and buyers retest the 6 December high of $47,314 after the $40,833 capitulation low." (165 B)

Weakness diagnosed: v3's $47,314 is stale by 7 Dec ~07:35 UTC — price already cleared the 6 Dec high ($47,314) and $48,000, live ~$48,147 with a 7 Dec high of $48,468. Its "retest the 6 December high" reasoning no longer describes the tape; the judge's criterion 3 penalises a reason that restates an already-cleared level.

## Market facts (verified live via web search, 7 Dec ~07:35 UTC)

- Binance BTC/USDT daily: 5 Dec close $43,079 (low $40,833, high $45,938); 6 Dec close $47,201 (high $47,314, low $42,939); 7 Dec so far open ~$43,846, high $48,468, live ~$48,147 at 07:34 UTC (Finnhub Binance feed), +9.8% in 24h, above $48,000.
- Cross-checks: CryptoSlate Binance $47,381 (earlier snapshot), Darvas composite $48,038 (06:24 UTC), CapTicker $48,267 (06:44 UTC) — all agree price is above $48,000 and rising into the close.
- No levels, dates, or news events invented beyond the above.

## Candidates (all ≤240 chars, one exact price + one reasoning sentence; 85–90% of v3 structure kept)

- V3 $47,314 (control, v3 verbatim)
- C1 $48,468 (202 B): "Bitcoin closes at $48,468 on 7 December. Buyers hold above $48,000 after clearing the 6 December high of $47,314, and the close pins the 7 December high of $48,468 as short covering runs out of sellers." — panel: step-5 A m2, nemotron lean B (circular: price IS the high it names).
- C2 $48,147 (192 B): "Bitcoin closes at $48,147 on 7 December. Momentum holds above $48,000 after the break of the 6 December high of $47,314, with buyers absorbing every dip back toward the $47,314 breakout level." — panel: step-5 A m3, nemotron lean B (snapshot price, weakly tied to a named level).
- C3 $48,200 (172 B): "Bitcoin closes at $48,200 on 7 December. The breakout above the 6 December high of $47,314 holds into the close as buyers defend $48,000 after the $40,833 capitulation low." — panel vs V3: step-5 A m4, nemotron A m3 (2-0).
- C6 $48,350 (174 B): "Bitcoin closes at $48,350 on 7 December. Buyers consolidate just under the 7 December high of $48,468 after clearing $48,000, with the 6 December high of $47,314 now support." — panel vs V3: step-5 A m4, nemotron lean A (2-0). Finalist head-to-head vs C3: step-5 B m3, glm-5.3 B m2, nemotron lean B (3-0).
- C7 $47,900 (160 B): "Bitcoin closes at $47,900 on 7 December. Profit-taking trims the 7 December high of $48,468 but buyers hold above the 6 December high of $47,314 into the close." — panel: step-5 A m3, nemotron lean B (round-ish $47,900 flagged).

## Panel (sequential; Ernie OpenRouter empty all session — 429-exhausted; crowllm-ernie upstream unavailable)

- Round 1 (each candidate vs V3): hcnsec step-5 clean verdicts — C1 A m2, C2 A m3, C3 A m4, C6 A m4, C7 A m3; crowllm nemotron — C3 A m3 clean, C6 lean A, C1/C2/C7 lean B (long-form, verdict line truncated by CLI cap).
- Round 2 (finalists C3 vs C6): step-5 B m3, glm-5.3 B m2, nemotron lean B; crowllm-ernie error (upstream unavailable).
- Raw: ~/workspace/makefun/btc7-v4/panel_results_v4.json + panel_results_v4_final.json

## A/B gate vs Best Version (v3): PASS (clear, not thin)

C6 beats v3 2-0 (step-5 margin 4, nemotron lean). C6 also beats the other finalist C3 3-0. The winning mechanism: the close consolidates just under the freshest checkable level (today's $48,468 high), not at an already-cleared level.
