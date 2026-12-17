"""The excuse your umbrella gave for vanishing in the rain.

Prints exactly one line (<= 280 characters), in the umbrella's own voice.
The twist: the umbrella never vanished -- its owner grabbed an identical
black umbrella from the cafe stand and left the real one watching.
"""

LINE = (
    "I didn't vanish, you did, with the wrong umbrella: at 7:42 you "
    "grabbed my identical twin from the cafe stand, bent rib and all, "
    "and for three storms I've watched you tell her she's irreplaceable."
)


def main() -> None:
    assert len(LINE) <= 280
    assert "\n" not in LINE
    print(LINE)


if __name__ == "__main__":
    main()
