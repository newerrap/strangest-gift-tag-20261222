#!/usr/bin/env python3
"""Writes one fictional English Christmas gift tag to /output/entry.txt."""
import os

TAG = "To Dad, from the smoke alarm: I've seen things. These socks are hush money. Learn to toast, not cremate."


def main():
    assert 1 <= len(TAG) <= 120, f"Tag length {len(TAG)} out of bounds (must be 1-120)"
    assert TAG.strip(), "Tag must not be only whitespace"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(TAG)

    os.chmod(out_path, 0o644)
    print(f"Wrote {len(TAG)} chars to {out_path}")


if __name__ == "__main__":
    main()
