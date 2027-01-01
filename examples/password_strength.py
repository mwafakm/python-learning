#!/usr/bin/env python3
"""Password strength scorer — entropy estimate + rule checks."""
import math, re, sys

def score(password: str) -> dict:
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"\d", password): pool += 10
    if re.search(r"[^A-Za-z0-9]", password): pool += 33
    entropy = round(len(password) * math.log2(pool), 1) if pool else 0
    label = ("weak" if entropy < 40 else "fair" if entropy < 60
             else "strong" if entropy < 90 else "excellent")
    tips = []
    if len(password) < 12: tips.append("use at least 12 characters")
    if pool < 60: tips.append("mix cases, digits and symbols")
    return {"length": len(password), "entropy_bits": entropy, "label": label, "tips": tips}

if __name__ == "__main__":
    pw = sys.argv[1] if len(sys.argv) > 1 else "password"
    print(score(pw))
