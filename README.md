# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/oliversmith74928-oss/mini-typescript-prompt-formula-20261208/rank.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/oliversmith74928-oss/mini-typescript-prompt-formula-20261208/reward.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A make.fun Text Mini entry for the bounty
[One-Shot TypeScript Prompt Formula](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351).

`main.py` (Python standard library only) writes a reusable prompt formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt`: the text a developer pastes to an AI coding
agent to produce a clean, zero-bug TypeScript app in a single pass. The
formula sets the agent's role, spells out concrete engineering constraints
(strict typing with no escape hatches, explicit error handling, tests, and a
clean build and lint gate), says how the agent verifies its own work and what
proof it must show before calling the app shipped, and stays adaptable across
projects through `[APP]`, `[STACK]`, and `[USER]` placeholders.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

The output is deterministic: two runs produce byte-identical `entry.txt`
(933 characters, within the 1–1000 character gate).

## License

MIT — see [LICENSE](LICENSE).
