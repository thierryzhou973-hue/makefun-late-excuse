"""The Funniest One-Line Late Excuse - original entry."""

import os

EXCUSE = (
    "Sorry I'm late: my houseplant staged an intervention "
    "about my alarm clock, and honestly, it had a point."
)


def main() -> None:
    assert len(EXCUSE) <= 160, f"Excuse too long: {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)
    print(f"({len(EXCUSE)} characters)")


if __name__ == "__main__":
    main()
