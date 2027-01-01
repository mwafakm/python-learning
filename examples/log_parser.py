#!/usr/bin/env python3
"""Mini auth-log parser: count failed logins per source IP."""
import re
from collections import Counter

FAILED = re.compile(r"Failed password for (?:invalid user )?(\S+) from (\S+)")

def failed_by_ip(lines):
    counts = Counter()
    for line in lines:
        m = FAILED.search(line)
        if m:
            counts[m.group(2)] += 1
    return counts

SAMPLE = [
    "sshd: Failed password for admin from 203.0.113.66 port 22",
    "sshd: Failed password for invalid user root from 203.0.113.66 port 22",
    "sshd: Failed password for admin from 198.51.100.7 port 22",
    "sshd: Accepted password for mwafak from 192.168.1.10 port 22",
]

if __name__ == "__main__":
    for ip, n in failed_by_ip(SAMPLE).most_common():
        print(f"{ip:<16} {n} failed logins")
