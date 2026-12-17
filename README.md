[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/afox63375-maker/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/afox63375-maker/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint — One Perfect Program

Entry for the make.fun bounty ($2 USDC)
`u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88`.

`main.py` (Python standard library only) writes a single Node.js 22
program (standard library only, well under the 1000-character limit) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Strategy

The embedded program is deliberately simple and exact:

- **First record wins** — it scans the input array once, storing each
  record in a `Map` keyed by `id` only when that id has not been seen
  before, so later duplicates never replace the original, even when
  they carry different data. `-0` and `0` are the same Map key, matching
  numeric equality.
- **Numeric sort** — survivors are ordered with an explicit
  less-than/greater-than comparison on `id`, so negative ids and large
  safe integers sort by value, not by text.
- **All fields preserved** — records are passed through untouched;
  nothing is rebuilt or filtered, so every extra field survives.
- Empty input naturally yields `[]`.

Running time is linear plus the final sort, and memory is proportional
to the number of distinct ids.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
echo '[{"id":2,"v":"b"},{"id":-1,"v":"a"},{"id":2,"v":"dup"}]' | node /tmp/out/entry.txt
# [{"id":-1,"v":"a"},{"id":2,"v":"b"}]
```
