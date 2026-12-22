"""Your Fridge Writes Your Dating Profile - one funny line."""
import os
from pathlib import Path

LINE = 'I keep the wedding cake of Marcus, 34, frozen for the one forkful he defrosts every anniversary — loyal, romantic, and legally divorced since 2022.'

def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
