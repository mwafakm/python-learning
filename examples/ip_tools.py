#!/usr/bin/env python3
"""IP helpers built on the standard ipaddress module."""
import ipaddress

def classify(ip: str) -> str:
    addr = ipaddress.ip_address(ip)
    if addr.is_private: return "private"
    if addr.is_loopback: return "loopback"
    if addr.is_reserved: return "reserved"
    return "public"

def expand(cidr: str, limit: int = 256):
    net = ipaddress.ip_network(cidr, strict=False)
    return [str(h) for h in list(net.hosts())[:limit]]

if __name__ == "__main__":
    print(classify("192.168.1.10"), classify("8.8.8.8"))
    print(expand("192.168.1.0/30"))
