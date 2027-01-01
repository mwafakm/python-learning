# 🐍 Python for Security — Learning Lab

A clean, structured Python learning project with a security flavor: every
concept is learned by building a small defensive tool. Written and maintained
by [Mwafak Ali Al-Mustafa](https://github.com/mwafakm) — Cyber Security
Engineer, Digital Forensics.

## 🧭 What's inside

- **`examples/password_strength.py`** — score a password, explain *why* it is weak or strong.
- **`examples/hash_checker.py`** — SHA-256 file integrity checker (the DF habit: hash everything).
- **`examples/log_parser.py`** — parse auth-style log lines and count failed logins per IP.
- **`examples/ip_tools.py`** — validate IPs, classify private/public, expand a /24 range.
- **`tests/`** — unit tests for every example. If it isn't tested, it isn't learned.

## 🚀 Run

```bash
python3 examples/password_strength.py "correct horse battery staple"
python3 examples/hash_checker.py README.md
python3 examples/log_parser.py
python3 -m unittest discover -s tests -v
```

## 🎯 Concepts covered

Functions & modules · strings & regex · file I/O · dictionaries & counters ·
classes & OOP basics · error handling · unit testing · CLI arguments ·
hashing & integrity · log analysis fundamentals.

## 📄 License

MIT — see [LICENSE](LICENSE).
