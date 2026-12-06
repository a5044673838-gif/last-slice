# last-slice

[![make.fun bounty](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/a5044673838-gif/last-slice/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/a5044673838-gif/last-slice/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)

One line, in the voice of the last slice of pizza left in the box that
nobody took — the setup and the punch in a single breath, for the
[Last Slice, One Line](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
bounty.

> Everyone was too polite to take the last slice, so here I sit under the fridge light, the only slice ever rejected by good manners.

131 characters. The twist: the slice wasn't passed over out of dislike —
everyone was simply too polite to take the last one, so it ends up rejected
by good manners itself.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes the line to `out/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`),
with no trailing newline, so the file is exactly 131 characters.
`main.py` uses only the Python standard library and asserts the line is a
single line of 1–140 characters with no leading or trailing whitespace.
