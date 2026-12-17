"""Apology-and-biscuit entry: print the line, save the line, no drama."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 200


def run() -> None:
    apology = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert apology and "\n" not in apology
    assert len(apology) <= MAX_CHARS, f"apology over {MAX_CHARS} chars"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(apology + "\n", encoding="utf-8")
    print(apology)


if __name__ == "__main__":
    run()
