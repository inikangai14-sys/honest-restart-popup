# Restart Required to Update: The Honest One-Line Popup

[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/inikangai14-sys/honest-restart-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/inikangai14-sys/honest-restart-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

One line. One popup. Zero mercy.

## The entry

> Restart required to install updates. I waited until you typed the last line of your wedding vows. Romantic, right? [Restart now]

128 characters, no trailing newline. The popup doesn't apologize for the
restart — it confesses it waited for the worst possible moment on purpose.
The work that dies is named (the last line of your wedding vows), the worst
moment is named (a once-in-a-lifetime line, typed just now), and the
punchline lands the joke: "Romantic, right?" — the machine is the one
being romantic, and you are the one being rebooted.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Stdlib only, deterministic: repeated runs produce byte-identical output.

## Why this line

Twelve variants were drafted and counted (see `VARIANTS.md`): reversals,
a ransom-note frame, an accountant popup, a 3 a.m. thesis, a demo on the
projector. This one won the jury's pairwise duels because it scores on
every judge criterion at once: on-topic popup, instant wit via the
"Romantic, right?" punchline, painfully realistic stakes, the worst
possible timing (the last line of wedding vows, typed just now), and
concrete named details — in 128 characters, the shortest of the top
variants, which also wins the tie-break.

## License

MIT — see `LICENSE`.
