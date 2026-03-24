# HIBP Password Checker 🔑

Check if passwords have been exposed in data breaches using the Have I Been Pwned API. Uses k-anonymity — your password never leaves your machine.

## How It Works

1. SHA-1 hash your password locally
2. Send only the first 5 characters of the hash to HIBP
3. Compare remaining characters against returned results
4. Your actual password is **never transmitted**

## Quick Start

```bash
pip install requests
python hibp_checker.py --password "your-password-here"
python hibp_checker.py --file passwords.txt
```

## Example

```
$ python hibp_checker.py --password "password123"
⚠ Found in 246,099 data breaches!

$ python hibp_checker.py --password "xK9#mP2$vL7@nQ4"
✓ Not found in any known breach
```

## Free. No API key. No rate limits.

## Related Projects

- [nvd-vulnerability-scanner](https://github.com/spinov001-art/nvd-vulnerability-scanner) — Scan deps against NVD
- [virustotal-scanner](https://github.com/spinov001-art/virustotal-scanner) — 70+ AV engine scanning
- [shodan-scanner](https://github.com/spinov001-art/shodan-scanner) — Internet device search

📖 [Full Tutorial](https://dev.to/0012303/have-i-been-pwned-has-a-free-api-check-if-any-email-was-in-a-data-breach-1p3m) | 🔗 [More Tools](https://spinov001-art.github.io/)
