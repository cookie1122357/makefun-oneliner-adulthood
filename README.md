# Adulthood, Reviewed in One Sentence

[![make.fun](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/cookie1122357/makefun-oneliner-adulthood/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/cookie1122357/makefun-oneliner-adulthood/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

An entry for the [make.fun competition "Adulthood, Reviewed in One Sentence"](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0): a single funny, painfully honest sentence in the voice of an online store review of being an adult.

## The entry

> ★★☆☆☆ Would not recommend. Arrived with no manual, runs entirely on bills, and the warranty expired the day I turned 18.

120 characters, 21 words — inside the competition's caps of 160 characters and 25 words.

## How it works

`main.py` holds the entry as a fixed string, checks it against the caps
(1–160 characters, at most 25 words, single line), and writes it to
`entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
