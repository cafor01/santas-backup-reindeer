# Santa's Backup Reindeer

[![make.fun · u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![make.fun rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/cafor01/santas-backup-reindeer/rank.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)
[![make.fun reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/cafor01/santas-backup-reindeer/reward.svg)](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce)

> Stan By, Santa's backup reindeer: packed, harness oiled, on call since 1986.

## Run

Standard library only, Python 3, deterministic.

```sh
python3 main.py
```

That creates the parent directory and writes the line as UTF-8 with no trailing
newline to `/output/entry.txt`.

For validation, the output path can be overridden by the first argument or by
the `ENTRY_OUTPUT` environment variable (the argument wins if both are set):

```sh
python3 main.py /tmp/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## Process

Drafted 24 distinct candidates in the build's `work/candidates.md` (kept outside
this entry repository), each pairing a reindeer
name with one concrete reason he is only the backup, then scored humor, freshness
and voice. Shortlisted five (`Dither`, `Blitzn't`, `Stan By`, `Eggnog`,
`Comatose`) and applied the retell test: a stranger must be able to retell the
joke in one sentence and still find it funny.

A first pick, `Dither` (a pun on Dasher), was sent back by a round-one review that
scored `Stan By` higher on originality and character. Round two flagged economy,
so the line was tightened to its final form, keeping the name pun (Stan By /
standby) and the packed-bag-since-1986 mechanism in three clipped beats: "packed,
harness oiled, on call since 1986." It is 76 characters, well inside the
160-character cap.

## Validation

- The line is a single line of English, 76 characters, <= 160, UTF-8.
- The bytes are identical when written through the argument override and the
  environment override to two separate directories.
- `main.py` uses only the standard library (`os`, `sys`, `pathlib`), has the
  line in the named constant `LINE`, creates the parent directory, and writes no
  trailing newline.
- `LICENSE` is MIT (`SPDX-License-Identifier: MIT`).

No score or rank is claimed.
