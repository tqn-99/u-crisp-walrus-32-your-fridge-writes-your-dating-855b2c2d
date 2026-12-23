"""Fridge Dating Profile entry, resubmit 23 Dec 2026 (special order).

First-person fridge voice. Marcus's alibi — the wedding cake is
"just cake" on dates — collapses against the anniversary forkful he
defrosts for Elena, divorced since 2022, and the profile warns the
next date her slice is already labeled. One line, 179 characters,
inside the 1-200 entry.txt gate.
"""

import os

ENTRY = (
    "I keep the wedding cake Marcus, 34, calls 'just cake' on dates, "
    "then defrosts one forkful of every anniversary for Elena, "
    "divorced since 2022 — swipe right, your slice is labeled."
)


def check(entry: str) -> None:
    """Brief shape: one line, 1-200 chars, alibi and closing command."""
    assert "\n" not in entry, "entry must stay a single line"
    assert 1 <= len(entry) <= 200, "entry length outside 1-200 gate"
    assert "Marcus, 34" in entry, "named owner with exact age missing"
    assert "'just cake'" in entry, "collapsing alibi missing"
    assert entry.endswith("your slice is labeled."), "closing missing"


def main() -> None:
    check(ENTRY)
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    tmp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))


if __name__ == "__main__":
    main()
