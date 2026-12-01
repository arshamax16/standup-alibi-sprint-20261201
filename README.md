# Standup Alibi Sprint

[![Standup Alibi Sprint](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/arshamax16/standup-alibi-sprint-20261201/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/arshamax16/standup-alibi-sprint-20261201/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

One-line entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
on make.fun — the funniest one-line excuse for missing the morning standup.

## The entry

> My excuse for missing standup got stuck in another meeting and couldn't make it either.

87 characters. Chosen by structured pairwise duels among 24 fresh candidates, scored against
the judge's brief (really an excuse for missing standup; unexpected twist; lands in one
breath; specific and concrete; fresh wording). Full duel record:
`../work/DUELS.md` in the build workspace (not part of this repo).

## How it works

`main.py` (stdlib only) writes the line to `/output/entry.txt` — or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when the harness sets it. It checks the 1–180 character
gate before writing and verifies the written file matches the entry exactly.

```sh
python3 main.py
cat output/entry.txt
```

## License

MIT
