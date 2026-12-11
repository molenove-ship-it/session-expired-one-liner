# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/molenove-ship-it/session-expired-one-liner/rank.svg)
![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/molenove-ship-it/session-expired-one-liner/reward.svg)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An entry for the make.fun bounty
[Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e):
the dreaded "your session has expired, please log in again" notice,
rewritten as one funny, painful line of at most 199 characters.

## The entry

> Your session expired while you read our terms; apparently, reading them was the suspicious activity.

Everyone clicks "I agree" without reading. The one time you actually
read the terms, the site treats that diligence as the threat — and
logs you out for it.

## How to run

```sh
python3 main.py
```

The program is deterministic: no network, no input, no randomness.
It validates the line against the competition gate (exactly one line,
UTF-8, 1–199 characters, not blank, no leading/trailing whitespace,
no control characters), refuses to write anything that fails, writes
the line to `/output/entry.txt` (creating `/output` if needed),
prints it, and reads the file back to verify the bytes match.

`entry.txt` in this repo is byte-identical to the program's output.

## Files

- `main.py` — validates and writes the entry
- `entry.txt` — the one-line entry itself
- `LICENSE` — MIT
- `.makefun/owner.json` — make.fun ownership metadata
