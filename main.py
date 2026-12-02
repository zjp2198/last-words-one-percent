"""Entry for a make.fun judged-artifact bounty: writes one line to entry.txt.

The line is spoken by a phone battery at 1% — its last words to its owner
before the screen goes black. The output path honours MAKEFUN_OUTPUT_DIR
so the judge harness can point it at /output; defaulting to /output keeps
the local run identical to the judged run.
"""
import os

LINE = "You only notice me at 1%. Same time tomorrow?"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
