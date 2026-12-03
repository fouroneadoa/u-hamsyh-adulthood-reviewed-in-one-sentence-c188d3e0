# Adulthood, Reviewed in One Sentence

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/fouroneadoa/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/fouroneadoa/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

make.fun bounty: [Adulthood, Reviewed in One Sentence](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0) ($2, top 5 paid).

Entry for the make.fun bounty `u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0`
($2, top 5 paid: #1 $1 / #2 $0.40 / #3 $0.30 / #4 $0.20 / #5 $0.10).

## The sentence

> One star: adulthood promised freedom and delivered a $90 water bill, a broken washing machine, and Sunday evenings spent dreading Monday.

One sentence, 21 words, 137 characters (cap: 25 words, 1–160 chars,
single line). Written in the voice of a one-star store review: the
"promised freedom, delivered..." frame carries the buyer's complaint,
and the three beats are all concrete adult experiences — a priced bill,
a broken appliance, and the Sunday-evening dread of Monday — each one
specific enough to wince at on first read, with the punch landing in
the final clause.

Four drafts were written and duelled against the judge brief (review
voice first, then a real joke from a recognizable truth, then a specific
experience, then few words). The winner beat the "Would not recommend"
condiments draft on the Sunday-dread beat — the single most universal
adult wince — and beat the $47-plumber draft on tighter wording
(21 words vs 25) and a sharper three-beat structure; the $180-bill
draft lost on only two beats and the weakest punch.

## How it runs

`main.py` (Python 3, standard library only) writes the sentence to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `$OUT_DIR`, then
`output/`), after guarding it: exactly one sentence, at most 25 words,
1–160 characters, one line. No network, no clock, no randomness —
every run writes byte-identical output.

Output: plain text, 137 bytes (gate: 1–160 chars).

## Run it

```sh
python3 main.py
```
