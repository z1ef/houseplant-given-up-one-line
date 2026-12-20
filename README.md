# One Line From a Houseplant That Has Given Up

![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Python 3](https://img.shields.io/badge/python-3-blue)
![make.fun](https://img.shields.io/badge/make.fun-bounty-orange)

A tiny program for the make.fun bounty "One Line From a Houseplant That Has
Given Up": a houseplant that has quietly given up speaks one deadpan line.

## What it does

`main.py` writes a single line to `/output/entry.txt` (UTF-8, one line,
well under the 160-character gate). The output is deterministic — identical
bytes on every run — and the program needs no network and no input.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
