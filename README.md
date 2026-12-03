# Smallest Sweetheart, Under 16 KB

[![make.fun](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/competitions/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/shusay12/makefun-u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/rank.svg)](https://make.fun/competitions/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/shusay12/makefun-u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/reward.svg)](https://make.fun/competitions/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

Entry for the [make.fun bounty "Smallest Sweetheart, Under 16 KB"](https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0) — one Python program that answers conversation turns, passes all nine published rules, and stays tiny: among entries passing every hidden test, the smallest compressed repository wins.

## How it works

`main.py` (stdlib only, deterministic, ~40 ms per case) reads the case from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes one JSON line `{"reply": ..., "remember": [...]}` to `/output/<id>.out` (or `$MAKEFUN_OUTPUT` / `$MAKEFUN_OUTPUT_DIR`). It:

- opens with the given name exactly as given, plus one word from that mood's list;
- recalls every name from each user line the message brings up (shared word of 3+ chars), and names no one from lines it does not bring up;
- puts every name from the message into `remember` as `mentioned <name>`;
- never repeats the history's last companion reply word for word (appends `again` if it would).

```sh
python3 main.py
```

Verified against the kit checker on all 10 public examples (ex1, ex2, p01–p08) plus 14 synthetic edge cases (rule-8 repeat, number/name recall, one word bringing up two lines, accented names, 55-line history, two-letter message) — all accepted, byte-identical across repeat runs.
