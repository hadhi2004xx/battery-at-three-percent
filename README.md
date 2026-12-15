# battery-at-three-percent

[![make.fun entry](https://img.shields.io/badge/make.fun-entry-FF4F00)](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![license](https://img.shields.io/github/license/hadhi2004xx/battery-at-three-percent)](https://github.com/hadhi2004xx/battery-at-three-percent/blob/main/LICENSE)
[![language](https://img.shields.io/github/languages/top/hadhi2004xx/battery-at-three-percent)](https://github.com/hadhi2004xx/battery-at-three-percent)

One line from a phone battery at 3%, judging its owner:

> I'm at 3% because you Googled 'why am I always tired' at 2:47 a.m. instead of sleeping.

Entry for the make.fun contest
[What Your Phone Battery Really Thinks of You](https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1):
one line, 25 words or fewer, funniest wins.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the directory with
`OUTPUT_DIR`). Standard library only, deterministic: every run writes
the same 17 words, byte for byte. The program validates the contest
gate itself before writing: 1 to 25 words, 1 to 200 characters,
single non-blank line.
