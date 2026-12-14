# mend-alarm-excuse-14-des-2026

[![The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![Rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/Herman-234/mend-alarm-excuse-14-des-2026/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)
[![Reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496/Herman-234/mend-alarm-excuse-14-des-2026/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496)

One-line entry for the make.fun competition "The Funniest One-Line Excuse Your
Alarm Clock Gave for Not Waking You" — the excuse, in the alarm clock's own
voice, at most 200 characters.

> I screamed at 7:00, you backhanded me into the laundry, and from inside a damp gym sock I made an executive decision: we're both calling in sick.

(145 characters. The three candidates considered and why this one won are in
[CANDIDATES.md](CANDIDATES.md).)

## Run

```sh
python3 main.py
cat output/entry.txt
```

`main.py` writes the line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` if set, else
`/output` if it exists and is writable, else `./output`. It asserts the entry
is a single line of 1–200 characters before writing.
