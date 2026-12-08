# One Bold Line: Crypto and AI Predictions for 2027
#
# The entry is a single bold prediction for crypto and AI in 2027. The
# program writes exactly that line to the output directory the grader
# hands it, and nothing else. Chosen from CANDIDATES.md (candidate 1):
# AI agents as crypto's largest traders plus Bitcoin crossing $100,000 on
# the post-quantum wallet migration — the two numbers come from the
# December 2026 news cycle (Standard Chartered's halved $100k target for
# 2027, ~2M BTC exposed to AI/quantum risk, the OpenAI + Anthropic
# post-quantum statement), so the line is bold, specific and checkable.

import os

PREDICTION = (
    "In 2027, AI agents become crypto's largest traders, and Bitcoin "
    "crosses $100,000 as 2 million BTC migrate to post-quantum wallets "
    "in the biggest wallet move in its history."
)


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def validated(line):
    """One sharp line, 1-200 characters, no surrounding whitespace."""
    clean = line.strip()
    if not clean:
        raise SystemExit("prediction is empty")
    if len(clean) > 200:
        raise SystemExit("prediction must be 1-200 characters, got %d" % len(clean))
    return clean


def main():
    line = validated(PREDICTION)
    target = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("Wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
