# The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up

[![The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/tranquilnaturevista-code/bed-excuse/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/tranquilnaturevista-code/bed-excuse/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)

Entry for the [make.fun bounty "The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up"](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698) ($2, 10 paid places, free to enter).

## What it does

`main.py` writes one original line, in the bed's own voice, to `/output/entry.txt`:

> I'm not holding you hostage — the blanket filed for custody, the pillow testified you finally looked peaceful, and Monday hasn't lost interest yet.

The bed pleads not guilty and immediately produces witnesses: the
blanket has filed for custody, the pillow has testified, and Monday
is still lurking outside. Three concrete bed details (blanket,
pillow, Monday dread) stack into one legal twist instead of a generic
"five more minutes" plea, and the custody framing makes the excuse
quotable on first read.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 147
characters of UTF-8 text (149 bytes; the em dash is multi-byte),
within the 1–280 character gate, on a single line.
