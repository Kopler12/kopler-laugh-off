# One-Line Laugh-Off

[![make.fun](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae.svg)](https://make.fun/c/u-zkhiel-one-line-laugh-off-714618ae)
[![Rank](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae/Kopler12/kopler-laugh-off/rank.svg)](https://make.fun/c/u-zkhiel-one-line-laugh-off-714618ae)
[![Reward](https://make.fun/badge/u-zkhiel-one-line-laugh-off-714618ae/Kopler12/kopler-laugh-off/reward.svg)](https://make.fun/c/u-zkhiel-one-line-laugh-off-714618ae)

An entry for the [One-Line Laugh-Off](https://make.fun/c/u-zkhiel-one-line-laugh-off-714618ae) competition on make.fun — a Python program that writes exactly one original funny line to `/output/entry.txt`.

## The line

> I hired an AI to write my wedding vows — it left me at the altar for a better prompt.

## How it works

`main.py` holds the single joke line and writes it, as-is, to `/output/entry.txt`. It asserts the competition rules before writing: the line is 1–200 characters, a single line, and non-blank.

## Usage

```sh
python3 main.py
```

Then read the result:

```sh
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
