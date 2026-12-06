# The Friday Ship Lie-Off — "It ships Friday..."

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/oxrhein/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/oxrhein/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/competitions/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

## The lie

> 'It ships Friday,' I said — 3 failing tests, 2 missing migrations, and a demo Monday 9 a.m. sharp.

## Why it wins

One concrete scene you can picture instantly — a developer hitting the
ship button on a Friday with the test suite still red — and the twist
lands on the very last words: the demo is Monday, 9 a.m. sharp. The
lie is one every tired shipper has actually told themselves: the
specific numbers (3 failing tests, 2 missing migrations) make it
believable instead of vague, and the Monday demo is the exact
consequence the lie is trying to outrun. A fresh angle, no
"works on my machine", no off-by-one — just self-deception with a
calendar deadline attached. One tight line, 98 characters, every word
working.

## How it works

`main.py` (stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
The gate requires UTF-8 text of 1–140 characters, not only whitespace;
this line is 98 characters, a single line.
