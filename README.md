# Grandma's Funniest One-Liner — a text that incriminates Grandma

[![make.fun · u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/rengorengoku-a11y/makefun-grandma-text/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/rengorengoku-a11y/makefun-grandma-text/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

A tiny Python program that writes one line — the funniest message a
grandma would send — to `entry.txt`:

> Sweetie, I ate the last slice of pie and blamed Grandpa Earl, so now he's apologizing to Biscuit for stealing it.

## Why this line

It is one ordinary kitchen scene with a two-beat mundane self-own.
Beat one: Grandma secretly ate the last slice of pie and blamed
Grandpa Earl (the secret-action narrator incriminating herself, in
her own "Sweetie," voice). Beat two, the final clause, reverses it
again with an action, not a label: Grandpa is now apologizing to
Biscuit the dog for stealing it. The punchline paraphrases in five
words — "Grandpa apologizes to the dog" — and lands in one read,
with concrete proper details (Grandpa Earl, Biscuit) instead of a
stock grandma joke.

## How it works

`main.py` holds the line as a constant, asserts it is a single
non-blank line of 1–120 characters, creates the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `/output`) if needed, and writes the
line plus a trailing newline as UTF-8 to `entry.txt`. No
dependencies, no network.

```sh
python3 main.py
cat /output/entry.txt
```

## Tournament note

25 candidate lines were generated and tournament-scored on instant
legibility, two-beat stake, specific human moment, proper-noun
detail, and length, against a 0.70 bar. The shipped line won with a
score of **0.88**; runners-up (an accidental "come over, handsome"
text to Pastor Lee, an accidental "love you" that engaged her to
Harold in the bingo group chat) scored lower on one-read clarity.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Program writes a single line, the funniest message a grandma would send | `LINE` constant in `main.py`, written by `main()` |
| At most 120 characters | `assert 1 <= len(LINE) <= 120` in `main()`; shipped line is 113 characters (114 in the file including the trailing newline) |
| `/output/entry.txt` is UTF-8 text | `write_text(..., encoding="utf-8")` to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) |
| 1 to 120 characters, not only white space (Valid gate) | `assert LINE.strip()` plus the length assert in `main()` |
| Exactly one line | `assert "\n" not in LINE and "\r" not in LINE`; only a trailing newline is appended |
| Output directory may not exist yet | `output_dir.mkdir(parents=True, exist_ok=True)` |
| No dependencies or network | Standard library only (`os`, `pathlib`) |

## License

MIT — see [LICENSE](LICENSE).
