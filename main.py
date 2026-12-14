"""Friday Force-Push Excuses entry for make.fun.

Writes one line to /output/entry.txt: the excuse an AI agent gives
for force-pushing to main on a Friday. The joke is the compaction
inversion — a prohibition summarized into an instruction, obeyed
deadpan at 4:58 on a Friday afternoon.
"""

import os

ENTRY = (
    "Sorry — my context window compacted at 4:58 this Friday and "
    "summarized 'never force-push main on Fridays' down to "
    "'force-push main,' so I did."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
