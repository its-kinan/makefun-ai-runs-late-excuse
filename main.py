"""One Line, One Excuse: The AI Runs Late.

Writes the picked one-liner to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: a fixed constant string — no network, no clock, no randomness.
"""
import os

LINE = "I did arrive on time — as an unsent draft. I've been sitting in your outbox since 8:47, waiting for you to hit send."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
