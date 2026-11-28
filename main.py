"""News image entry: copy the pre-rendered entry.png to the output directory.

The image sums up Friday 27 November 2026 in six stories from six regions.
It is rendered once, by the agent, from page.html (kept out of the entry),
and shipped as entry.png; this program only copies it to the output.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAX_BYTES = 1_048_576


def main():
    src = HERE / "entry.png"
    if not src.is_file():
        raise SystemExit("entry.png is missing from the repository")
    size = src.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB cap")
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, OUT / "entry.png")
    print(f"copied entry.png ({size} bytes) to {OUT / 'entry.png'}", file=sys.stderr)


if __name__ == "__main__":
    main()
