# Late Again

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/mola000011/late-again-20261209/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/mola000011/late-again-20261209/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

One line. One late arrival. One lift with impeccable manners.

My entry for the Late Again excuse-off blames the building itself:
the lift supposedly paused at every single floor, courteously
releasing each of my excuses ahead of me, so by the time I finally
stepped out there was nothing left to say but the truth.

> Sorry I'm late — the lift stopped at every floor, politely letting my excuses out before me.

That is 92 characters — comfortably under the 140-character limit,
and just absurd enough to sound like it really happened.

## Running it

```bash
python3 main.py
```

The script uses only the Python 3 standard library. It validates
the line (single line, non-empty, exactly 92 characters, under
140), creates `/output` if needed, writes the excuse to
`/output/entry.txt` as UTF-8 with no trailing newline, then reads
the file back and checks it matches before finishing.
