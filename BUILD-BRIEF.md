# Build Brief — The Funniest One-Line Excuse for Being Late

- Slug: `u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010`
- Repo: `lycann666/funniest-late-excuse-one-line`
- Deadline: 13 Dec 2026 07:05 WIB (2026-12-13T00:05:00Z)
- Kit CLI: `~/workspace/makefun/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010-kit/cli/makefun.mjs` (single level, verified with find)

## Rules contract (RULES.txt, read in full)

- A program (`main.py` or `main.ts` at repo root) writes exactly one line
  of text, 1–120 characters, UTF-8, not only whitespace, to
  `/output/entry.txt`. Over 120 characters, more than one line, or empty
  fails the gate and is not judged. Cap verified from RULES: **120**.
- The excuse must be original, human and funny — not a generic template
  like "traffic was bad". Free to enter; one entry per program run.
- Judge (house, pairwise, no ties) weighs, most important first:
  1. Is a one-line excuse for being late (anything else loses).
  2. Is funnier.
  3. Feels more human.
  4. Is more original.
  5. Is drier, more specific and more surprising rather than a generic
     template. Length for its own sake does not count.

## Quality Gate method

20 candidates with distinct premises (no stock alarm/traffic, no inside
jokes, no pigeons-conference-doorstep premise — that belongs to the twin
excuse bounty), then pairwise elimination. Watch's seed ("bed filed for
custody", gate 22/25) was entered as candidate 1 only; the winner below
was generated and won on its own.

## The 20 candidates

1. My bed filed for custody of me this morning, and honestly, it had the stronger case.
2. I left on time, then my houseplant looked at me like that, so we had to talk.
3. Sorry, my cat sat on my shoes and legally that made them her shoes until she moved.
4. I was ready at eight; my other sock has been in witness protection since the dryer.
5. My GPS said "recalculating" in a tone I needed a minute to recover from.
6. I got dressed, saw myself in the mirror, and we both agreed to start over.
7. Sorry, I waved back at someone who wasn't waving at me and had to move cities briefly.
8. My toddler hid my keys in a shoe, then hid the shoe in a more ambitious shoe.
9. I left early, but the elevator stopped at every floor to collect people with better stories.
10. My umbrella opened indoors and I had to wait out the curse responsibly.
11. Sorry, I put on deodorant, remembered I'd already done it, and lost confidence in the whole timeline.
12. I was outside on time, then remembered my phone, my wallet, and eventually my dignity, in that order.
13. My dog heard the word "walk" in my thoughts and filed a formal objection.
14. Sorry, the barista wrote my name so wrong I had to attend as a different person first.
15. I tried to leave, but my jeans from 2019 staged an intervention.
16. My reflection blinked second, so I stayed home until we could trust each other again.
17. Sorry, I answered "you too" when the waiter said enjoy your meal, and needed to sit with that.
18. Sorry, I left on time, got in my car, remembered I don't own one, and apologized to a stranger's dashboard.
19. My house key was in my pocket the whole time, which felt like a betrayal I had to process at the door.
20. Sorry, I took a shortcut through my own kitchen and got distracted by toast with main-character energy.

## Pairwise elimination (summary)

Round 1 (winner first): 1>20, 18>3, 7>10, 16>5, 14>8, 6>11, 19>4,
17>2, 15>9, 12>13. Losers fell on stock premises (cat-on-shoes,
elevator), punchlines that need a second beat to land (GPS tone, curse),
or cuteness over surprise (houseplant, dog).

Round 2: 18>1 (the car twist is a real event with a victim; the bed is a
metaphor), 7>16 (human embarrassment beats spooky), 14>17 ("you too" is
a well-worn bit), 6>15 (mirror restart is drier than jeans), 12>19
(dignity last is the sharper list).

Semifinal round-robin (18, 7, 14, 6, 12): 18 went 4–0; 7 went 3–1
(beating 14, 6, 12); 14 beat 6 and 12; 12 beat 6.

Final: **18 beats 7.** Both are social-embarrassment excuses, but the
wave is a familiar premise with a fresh coat, while sitting in a
stranger's car and apologizing to its dashboard is a specific, visual,
self-incriminating scene nobody templates.

## Gate scores (1–5 per judge criterion)

Winner (18): excuse 5 · funnier 4 · human 4 · original 5 ·
dry/specific/surprising 5 = **23/25**. 107/120 characters.

Runner-up (7): excuse 5 · funnier 4 · human 5 · original 3 ·
dry/specific/surprising 4 = 21/25. 86/120 characters.

Watch seed (1) for reference: 5 · 4 · 4 · 4 · 4 = 21/25 in this field —
strong, but it lost head-to-head to 18 in round 2.

- 3-second test: pass — "left on time… don't own one… stranger's
  dashboard" parses in one read; the twist lands mid-line and the last
  word is the punchline.
- Freshness test: pass — no alarm, no traffic, no pet, no pigeons; the
  premise (confidently entering a car you don't own) is not a stock
  late-excuse template, and the apology to the dashboard (not the owner)
  is the dry, specific detail criterion 5 rewards.
- Gate threshold 20/25: winner 23/25 — submit, not skip.

## Output

`main.py` writes exactly the winning line (plus a trailing newline) to
`/output/entry.txt`, validating length/single-line/UTF-8 and round-trip
verifying the file before exiting 0. `ENTRY_OUTPUT` overrides the path
for local runs.
