#!/usr/bin/env python3
"""SHA-256 integrity checker — hash evidence before and after handling."""
import hashlib, sys

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(f"{sha256_file(p)}  {p}")
