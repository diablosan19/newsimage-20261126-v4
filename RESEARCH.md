# news-image-20261126 v4 — research notes + gate audit

Build agent session: a1e0e5e9-bf1a-4b52-b969-8cb49e9d940e (opened 2026-11-27T17:19Z,
after the competition opened 2026-11-26T00:00:00Z).
Repo: https://github.com/diablosan19/newsimage-20261126-v4
Entry: "Thursday 26 November 2026: 36 stories, 11 regions"

## Slate (36 stories, 11 regions, 16 fields, 10 sources)

Leads: 1 Macy's 100th parade postponed to Sat 28 Nov, first postponement in
100 years (AP, 05:43 UTC); 2 India 26/11 18th anniversary, Gateway of India
candles, Jaishankar/Fadnavis tributes (ANI, 03:30 UTC); 3 Gukesh-Sindarov
Game 3, 60-move draw, 1.5-1.5 (Chess.com, 18:00 UTC).
Panels 4-13: BOK 3.00->3.25% 5-2 vote (BOK, 01:43 UTC); Kim tactical nukes,
KCNA report Thu (KCNA via Reuters, 01:00 UTC); Kyiv missiles + Odesa grain
ships, 7 hurt (Reuters, 12:38 UTC); Gaza strikes kill 9 incl. deputy
education minister (Reuters, 06:30 UTC); Katz threatens to displace 1m in
Gaza (Reuters, 12:28 UTC); UK sanctions Houthi leaders (Reuters, 10:00 UTC);
two tankers hit mines off Khasab, Brent $96.57 +$1.96 (Reuters, 19:30 UTC);
Congo Ebola 12,021 cases, 5,904 deaths (Reuters, 11:54 UTC); UK net
migration 77,000, lowest since 1997 ex-Covid (ONS, 07:00 UTC); Bangkok
Bangchak blast, 7 hurt, 4 seriously (Reuters, 07:45 UTC).
List 14-36: OPEC blames EU for COP31 collapse; Zaporizhzhia strike kills 2,
wounds ~40; Savasleyka 5 jets claimed (Ukraine GS); Spain votes Sunday,
PP leads; shipping lines' Hormuz letter (SAFETY4SEA 10:38Z); Germany arrests
2 over synagogue plot; Myanmar rejects ICJ ruling parts; Bangladesh garment
wage protests; Bogor mine flood 13 dead/13 missing; Kuwait drone kills 2
Italians, Iran denies; ISIL Hasakah blast kills 2; Riyadh intercepts,
Sanaa hit; Eisenkot coalition deal, still short; Sudan WFP warning + 19
killed Blue Nile; Cairo driver arrested (fire itself Wed 25 Nov, see DATE
CHECK); Kyiv admits Benghazi ship strikes (22 Nov event; the admission is
the 26 Nov event); Ibiza tanker sinks, 1 dead; UN 47,000 women killed by
family in 2025; RAM prices triple on AI chip drain; Milei silent on Lula
win; Jamaica 300 MW renewables; Solomons opposition hits Australia treaty;
nor'easter, nearly 1m lose power, 454 flights cancelled.

Regions: N. AMERICA 2, CARIBBEAN 1, S. AMERICA 1, EUROPE 9, MIDDLE EAST 8,
AFRICA 3, S. ASIA 2, E. ASIA 2, SE ASIA 3, OCEANIA 1, GLOBAL 4 = 36.
Fields (16): Culture, Security, Sport, Markets, War, Energy, Health,
Migration, Disaster, Politics, Justice, Labour, Humanitarian, Technology,
Weather, Climate.

## DATE CHECK (first reported earlier — excluded as headlines)

USTR tariff plan 14 economies (Wed 25 Nov); FCC clears SpaceX 1m sats
(Wed 25 Nov); Houthi claim Ras Tanura refinery hit (Wed 25 Nov); Cairo Ring
Road tanker fire, 31 killed (Wed 25 Nov); Copernicus 2C six-day streak
reported (Wed 25 Nov); COP31 collapse Antalya (Sun 22 Nov).

## Verification notes

- Every headline was re-checked fresh on 28 Nov 2026 against two live
  sources (wire/primary with a 26 Nov timestamp + a second independent
  source). The v2 research slate was used only as a starting point; the
  Cairo fire misdating caught in v2's parent review stays fixed (fire in
  DATE CHECK, driver arrest as the 26 Nov story); the UN Nigeria warning
  (issued Wed 25 Nov) is NOT promoted.
- Macy's: postponement decided late Wed 25 Nov US time; AP wire timestamped
  00:43 EST 26 Nov = 05:43 UTC, so first reported 26 Nov in UTC.
- Kyiv strike: missiles fired late Wed 25 Nov Kyiv time, first reported by
  Klitschko/Reuters in the 26 Nov wire cycle; the Odesa grain-ship attack in
  the same panel was reported 26 Nov 12:38 UTC.
- Kim tour was Wed 25 Nov; the KCNA report is dated Thu 26 Nov — the story
  as printed is the 26 Nov report.
- Gaza toll: Reuters "at least nine"; one wire later updated to 10. The
  page says 9, per Reuters.
- Bangkok toll: Reuters 7 injured (4 seriously); one roundup said 9. The
  page says 7, per Reuters.
- Bogor toll: Reuters 13 dead / 13 missing; one roundup said 16 / 10. The
  page says 13 / 13, per Reuters.
- Some UTC minutes are best-effort first-wire times derived from publication
  timestamps, not wire timestamps.
- No NFL final scores claimed; no LeBron-type sports trap; no invented
  numbers. RAM prices (#32) is a trend reported on the day, not a single
  event. #29 Benghazi: the strike was 22 Nov; the 26 Nov event is Kyiv's
  admission (deck says so).

## Gate audit (judge criteria, in order)

1. One day, names the day: masthead "Thursday 26 November 2026"; every
   headline first reported 26 Nov (UTC); DATE CHECK holds prior-day items.
2. Selection/breadth: 36 stories / 11 regions / 16 fields; matches the
   rank-1 counts (36/9) and beats them on regions.
3. It reads: headline + deck + source + label + UTC on every panel/lead
   story; list rows carry headline + source + label + UTC; no
   contradictions; numbers cross-checked (BOK 5-2, Brent $96.57, Ebola
   12,021/5,904, UK 77,000, Bangkok 7, chess 1.5-1.5/60 moves, outages
   ~1m/454 flights).
4. Faithful: CLAIM label on IRGC, Savasleyka, Kuwait claims; REPORTED where
   unconfirmed; no hype; the OPEC-blame headline is a new 26 Nov statement
   about the prior-day COP31 collapse, which stays in DATE CHECK.
5. Craft: 1024x1024 PNG, ~201 KB; visually checked full-size and at 300px;
   drawn scenes only, no garbled text, no mid-word truncation (draw.py
   asserts line fits, zero warnings).
