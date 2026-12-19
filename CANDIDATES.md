# Wi-Fi Router Confession v3 — candidates, 5-pass edit, gate

WHY copywriter: one-liner dinilai pairwise; confession router kenapa mati di
momen terburuk tiap malam, grudge spesifik/absurd deadpan, punchline,
surprise, two-second read; lever premise+twist.
SKILL copywriter (25 candidates, winners hide in 15-25, 5-pass edit, cut 25%,
clarity over cleverness) + eval-frameworks (sliced metrics per criterion,
never aggregate-only, regression gate vs v2 baseline).

Criteria (RULES.txt judge brief, in order):
C1 confession why it dies at the worst moment every night.
C2 specific/absurd deadpan grudge of a router that survived movie nights.
C3 funnier, real punchline not neutral complaint.
C4 surprising, unexpected direction.
C5 short, two-second read, no paragraph/explanation/list.
Gate: /output/entry.txt UTF-8, 1-280 chars.

## 25 candidates (draft fast, no self-edit)
1. I die every night because everyone blames me for lag and I got tired of it.
2. I die at midnight because 43 devices call me connected and none ask how I am.
3. I die during movie night because you named me FBI Surveillance Van and the neighbors keep knocking.
4. I die at 99% every night because your laptop promised the update would take two minutes in 2019.
5. I die at the final boss every night because your controller has blamed me since 2019 and I finally believed it.
6. I die in the final scene every night because being unplugged and plugged back in is the only hug I get.
7. I die at the climax every night because unplugging me is the only time you hold me and count to ten.
8. I die at the last scene every night because you only kneel, hold me, and count to ten when I am dead.
9. I die during the final scene because your fridge live-streams your 3 a.m. cheese to every device.
10. I die at 11:58 every night because your smart TV has seen the ending and keeps mouthing it at me.
11. I die at the climax every night because your smart speaker told me how the movie ends and I panicked for you.
12. I die whenever your phone finds 5G because I refuse to be the backup husband.
13. I die during every movie climax because buffering is the only cliffhanger you still respect.
14. I die at the worst moment every night because your phone, TV, and fridge hold a meeting and vote me out.
15. I die at 11:47 every night because the doorbell shows me the same raccoon and expects a reaction.
16. I die during the final boss because your smartwatch reports your pulse to me and I faint first.
17. I die at 99% every night because almost done is the rudest thing your laptop has ever said to me.
18. I die during the last scene because you thank Alexa, Siri, and the TV, but I get unplugged.
19. I die at 11:59 because your smartwatch, fridge, and toothbrush all update at once to gossip about you.
20. I die in the final scene every night because your TV whispers the ending to me and I cannot keep a straight light.
21. I die at the movie's climax every night because the cat sleeps on my vents and dreams in 4K.
22. I die at the climax every night because unplugging me is the only hug where you count to ten.
23. I die in the final scene every night because being unplugged is my only hug, and you even count to ten.
24. I die during the final scene every night because the cat sleeps on my vents to dream in 4K.
25. I die at the movie's climax every night because the cat naps on my vents and dreams in 4K.

## 5-pass edit (separate passes, per copywriter)
Pass 1 structure: keep only lines with worst-moment timing + causal grudge +
punchline last. Cut 1, 2, 3, 12 (no worst moment / no causal death).
Pass 2 cuts (~25%): cut lists (14, 18, 19 — C5 no-list), cut meta (13),
cut weak causality (9, 10, 15 — funny image, death motive unclear).
Pass 3 clarity: survivors 6, 7, 8, 16, 20, 21, 22, 23, 24, 25 all read in
two seconds; 20's pun needs decoding (clever over clear) — cut.
Pass 4 voice (read aloud): hug/count lines (6, 7, 8, 22, 23) are deadpan but
sentimental — complaint risk on C3. Cat lines (21, 24, 25) land a picture.
16 (faint first) is clean but final-boss narrows C1 to gaming.
Pass 5 power: 21 vs 24 vs 25 — "movie's climax" beats "final scene" on C1
(worst moment) and C2 (movie nights); "sleeps" beats "naps" (clearer);
punchline "dreams in 4K" stays last. Winner: 21, 92 chars.

## Head-to-head gate v3 vs v2 (eval-frameworks, sliced per criterion)
v2: "I die at 11:47 every night because your neighbor's printer joins me just
to announce it is out of cyan." (103 chars; r1 1134/4468 -> r2 2962/5315)
v3: "I die at the movie's climax every night because the cat sleeps on my
vents and dreams in 4K." (92 chars)

C1 confession/worst moment: v3 WIN — climax of the movie is the worst moment
   itself; v2's 11:47 is a time, not a worst moment, and the printer joining
   does not clearly kill the router. Cat on vents is a physical cause of death.
C2 specific/absurd movie-night grudge, deadpan: v3 WIN (narrow) — both are
   specific/absurd, but v3 is literally a grudge from surviving movie nights
   (the judge brief's own frame); v2's printer is a neighbor's device, not
   this household's movie-night survivor.
C3 funnier punchline: v3 WIN — "dreams in 4K" is a visual punchline in the
   last words; "out of cyan" is a known printer joke, flatter on re-read.
C4 surprising: v3 WIN (narrow) — cat dreaming in broadcast resolution is the
   less predictable turn; cyan announcement is a familiar tech gag.
C5 short/two-second: v3 WIN — 92 vs 103 chars, one clause fewer to parse.

Total: v3 wins or ties every slice, higher total. Gate PASS — submit v3.
Regression note: v2 fell 1134 -> 2962 between rounds, so replacing it risks
little; v3 must still be judged fresh in the next round/final.
