# Funniest One-Line Programmer Horoscope

[![Funniest One-Line Programmer Horoscope](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![Rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rayarvan77/programmer-horoscope-one-liner/rank.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![Reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rayarvan77/programmer-horoscope-one-liner/reward.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

Entry for the [Funniest One-Line Programmer Horoscope](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) on [make.fun](https://make.fun).

## The horoscope

> Scorpio: Mercury enters your deploy pipeline this week, so Friday's release will break in a way nobody can reproduce — especially you.

**134 characters** — inside the 1–159 character limit, exactly one line.

## Concept

A proper horoscope voice — star sign, planetary transit, second-person forecast — aimed at the one fear every developer actually has: the Friday deploy that breaks in a way nobody can reproduce. The sting lands last ("especially you"): the bug is unreproducible even by the person who shipped it. Deliberately avoids the stock material the brief bans (it works on my machine, 404, coffee, have you tried turning it off and on) and the worn horoscope phrases.

## How it works

`main.py` (Python standard library only, fully deterministic) holds the line as a constant, validates it against every gate in the brief — 1–159 characters, exactly one line, non-empty, no leading or trailing whitespace, no control characters — then prints it and writes it to `/output/entry.txt`.

Run it with:

```sh
python3 main.py
```
