"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes exactly one text to entry.txt under the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import sys
from pathlib import Path

ENTRY = "One kilo of pizza, 60g of protein, zero guilt: a thin wholemeal base loaded with 300g chicken breast, 150g low-fat mozzarella, 200g passata, spinach, mushrooms and a whisper of chilli. It bakes in 12 minutes at 220C, feeds two hungry humans or one very determined one, and proves high-protein food doesn't have to taste like punishment. This is not a diet pizza. This is a pizza that happens to be a protein shake in disguise — crispy, cheesy, and gone in ten minutes."
MAX_CHARS = 600


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    path = output_path()
    path.write_text(text, encoding="utf-8")
    path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
