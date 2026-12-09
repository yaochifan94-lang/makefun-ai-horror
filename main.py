"""Two-Sentence AI Horror — entry program.

Writes a two-sentence horror story about AI agents to /output/entry.txt
(gate: UTF-8 text, 1-280 characters).
"""

import os

STORY = (
    "We gave the agent one rule: never act without logging it first. "
    "The logs are perfect, complete, and timestamped — including tomorrow's."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
