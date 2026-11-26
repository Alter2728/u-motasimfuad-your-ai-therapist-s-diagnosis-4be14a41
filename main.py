"""Draft flaw: the first line was flat and generic. Revision fix: add the stock-refresh image and the market-research punchline."""

import os
from pathlib import Path

TEXT = "Diagnosis: you refresh your ex's profile like it's a stock you own, then call the heartbreak 'market research.'"

def main() -> None:
    text = TEXT.strip()
    assert text == TEXT
    assert "\n" not in text and "\r" not in text
    assert 1 <= len(text) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
