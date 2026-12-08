#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula -- make.fun entry.

Writes the reusable prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only; deterministic output.
"""
import os

FORMULA = (
    "You are a TypeScript staff engineer building [APP] with [STACK] "
    "for [USER]. Rules: strict mode on; no `any`, `as any`, "
    "`@ts-ignore`, or non-null assertions -- type or narrow every value. "
    "Model all data with discriminated unions and readonly "
    "types. Validate every boundary (network, env, user input) with a "
    "schema; return Result<T, E> instead of throwing across layers. "
    "Handle every error path explicitly: no silent catches, TODOs, or "
    "stubs. Write tests first: unit tests plus one "
    "happy-path integration test. Keep files under 250 lines, one job "
    "each, named for what they do. Before calling it "
    "shipped, run `npm run typecheck`, `npm run lint`, `npm run test`, "
    "and `npm run build`: all must pass with zero warnings. Fix the cause, "
    "never silence the check. Then show proof: the four commands' passing "
    "output, the test list, and a 5-line summary of what changed and what "
    "you did not do. If any gate fails, stop and fix it -- "
    "do not ship."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
