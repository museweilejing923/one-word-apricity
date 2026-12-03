# one-word-apricity

[![make.fun · u-pad1221-the-easiest-bounty-in-the-world-e131fe1b](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/museweilejing923/one-word-apricity/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/museweilejing923/one-word-apricity/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

The entry:

> Apricity

8 characters, limit 280.

Apricity means the warmth of the sun in winter. It is a rare word, yet its picture arrives in one breath: cold air, low light, and the small mercy of sun on skin. Rather than reaching for the obvious beautiful word, this entry picks a fresher one with a real charge of feeling, and in December its seasonal timing gives it a weight no generic pretty word can match. It stands alone and needs no explanation to hit.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and checks it before anything is written. A `word_count` helper counts the whitespace-separated words, and the voice check reports the actual count when it is not exactly one. The letters-only rule uses `str.isalpha`, so punctuation or digits are rejected with the offending text named. The shape check rejects a blank line, a line past 280 characters, any control character, and any text that is not encodable as UTF-8. The first failure prints its reason to stderr and stops with exit code 1, so a rejected entry never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 280 characters, no control characters, encodable as UTF-8
- `validate_voice` — `word_count` is exactly 1 (error names the count), `str.isalpha` letters only, no edge whitespace
