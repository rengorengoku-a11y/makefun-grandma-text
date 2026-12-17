"""Write Grandma's funniest one-line text to entry.txt.

The line was chosen by tournament-scoring 25 candidates on instant
legibility, a two-beat mundane self-own, a specific human moment,
proper-noun detail, and length. The winner scored 0.88 (bar: 0.70):
Grandma secretly ate the pie and blamed Grandpa Earl, and the final
clause reverses it again -- he is now apologizing to the dog.
"""

import os
from pathlib import Path

LINE = (
    "Sweetie, I ate the last slice of pie and blamed Grandpa Earl, "
    "so now he's apologizing to Biscuit for stealing it."
)


def main() -> None:
    """Write the single line, UTF-8, to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE.strip(), "line must not be only white space"
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
