"""One-sentence office joke entry for make.fun.

Reads the joke from line.txt (next to this file) and writes it, unchanged,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only, no network, no randomness, no wall-clock time: deterministic.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "line.txt"), "r", encoding="utf-8") as f:
        joke = f.read().strip()
    if not joke:
        raise SystemExit("line.txt is empty")
    if len(joke) >= 200:
        raise SystemExit("joke must be under 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(joke)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
