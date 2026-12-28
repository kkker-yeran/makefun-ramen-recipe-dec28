#!/usr/bin/env python3
"""Write a one-line ramen recipe entry."""

import argparse
import pathlib

LINE = (
    "Simmer 800ml chicken stock with 2 tbsp miso, 1 tbsp soy, garlic, "
    "ginger and sesame oil, boil ramen 3 min in it, top with a 6.5-min "
    "egg, scallions, nori and chili oil, and melt in cold butter for silk."
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Emit the ramen recipe line.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Path to write the entry to (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    assert LINE.isascii(), "entry must be ASCII"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 200, f"entry too long: {len(LINE)} chars"

    out = pathlib.Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="ascii")
    print(LINE)


if __name__ == "__main__":
    main()
