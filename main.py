"""Indonesia in One Line — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one line promoting Indonesia to the world.
"""
import os
from pathlib import Path

TEXT = (
    "Seventeen thousand islands, one sunrise over Bromo, nasi goreng at "
    "2 AM, and strangers who insist you are family — Indonesia doesn't ask "
    "you to visit, it dares you to leave."
)

MAX_CHARS = 280


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
