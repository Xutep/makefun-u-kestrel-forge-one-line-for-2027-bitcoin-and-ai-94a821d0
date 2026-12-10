"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction (at most 200 characters)
about Bitcoin and AI agents in 2027 to /output/entry.txt.

The prediction stakes two claims the end of 2027 can prove right or
wrong: a concrete event (an AI agent autonomously paying bitcoin
on-chain for real work) and a price threshold (BTC closing the year
under $250,000), plus the reasoning that ties them together.
"""

import os

PREDICTION = (
    "By end-2027, an AI agent will autonomously pay bitcoin on-chain "
    "for real work \u2014 yet BTC closes the year under $250,000, because "
    "agents move money faster than humans move their minds."
)


def main():
    line = PREDICTION.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("prediction must be 1-200 characters, got %d" % len(line))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
