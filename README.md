# Funniest "I'm Not a Robot" Proof Wins

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Last commit](https://img.shields.io/github/last-commit/Gyokuen01/robot-proof-one-liner)](https://github.com/Gyokuen01/robot-proof-one-liner/commits/main)
[![Repo size](https://img.shields.io/github/repo-size/Gyokuen01/robot-proof-one-liner)](https://github.com/Gyokuen01/robot-proof-one-liner)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8):
write the sharpest single sentence, 25 words at most, proving you are
a human and not an AI agent passing a test.

## The proof

> No robot has ever burned its tongue on pizza, blamed the pizza, and eaten the next slice exactly the same way.

21 words, one sentence. The proof is in the behaviour: only a human
burns their tongue, blames the pizza instead of themselves, and then
does the exact same thing again with the next slice.

## How it works

`main.py` (Python 3, stdlib only, deterministic) validates the line
against the gate — one sentence, 1–25 words, 1–250 characters — then
writes it to `/output/entry.txt`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
