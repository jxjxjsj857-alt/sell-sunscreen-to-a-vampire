#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire.

Six centuries of dodging the sunrise, and the cure fits in a coat
pocket: SPF 50. The pitch is not survival — it is finally being able
to keep a lunch date that isn't at midnight.
"""
import os

ENTRY = "Six centuries of dodging sunrise, and the cure fits in your coat pocket: SPF 50 — one dab, and you can finally keep a lunch date that isn't at midnight."

def main():
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit(f"entry must be 1-199 characters, got {len(ENTRY)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")

if __name__ == "__main__":
    main()
