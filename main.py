#!/usr/bin/env python3
"""One Line, One Whole Story - entry program.

Writes one line (127 characters) that holds a complete tiny story:
someone in it (Mara), something changing (she walks the long way
home), and an ending that lands.
Writes to /output/entry.txt in the make.fun sandbox,
and to ./output/entry.txt locally.
"""
import os

SENTENCE = (
    "Mara kept the last lamp on for the night cleaner, "
    "then walked home the long way so the light could "
    "follow her a little farther."
)

def main():
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        out_path = os.path.join(os.path.dirname(__file__), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {out_path}")

if __name__ == "__main__":
    main()
