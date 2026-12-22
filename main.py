"""Fridge Dating Profile entry.

The fridge speaks in first person: it keeps Marcus's wedding cake
frozen for one anniversary forkful a year, which reads loyal and
romantic until the closing fact lands — the couple divorced in 2022.
"""

import os

ENTRY = (
    "I keep the wedding cake of Marcus, 34, frozen for the one "
    "forkful he defrosts every anniversary — loyal, romantic, and "
    "legally divorced since 2022."
)


def validate(entry: str) -> None:
    """Guard the brief shape: one line, named person, reversal ending."""
    assert "\n" not in entry, "entry must stay a single line"
    assert 1 <= len(entry) <= 1000, "entry length outside brief bounds"
    assert "Marcus, 34" in entry, "named person with exact age missing"
    assert entry.endswith("legally divorced since 2022."), "reversal ending missing"


def main() -> None:
    validate(ENTRY)
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    tmp_path = os.path.join(output_dir, ".output.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.replace(tmp_path, os.path.join(output_dir, "output.txt"))


if __name__ == "__main__":
    main()
