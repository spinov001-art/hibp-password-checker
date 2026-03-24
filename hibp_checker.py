"""HIBP Password Checker — check passwords against known data breaches."""
import hashlib, requests, argparse, sys

def check_password(password):
    sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    r = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=10)
    for line in r.text.splitlines():
        h, count = line.split(":")
        if h == suffix:
            return int(count)
    return 0

def main():
    parser = argparse.ArgumentParser(description="Check passwords against HIBP")
    parser.add_argument("--password", help="Password to check")
    parser.add_argument("--file", help="File with passwords (one per line)")
    args = parser.parse_args()
    if args.password:
        c = check_password(args.password)
        print(f"⚠ Found in {c:,} breaches!" if c else "✓ Not found in any breach")
    elif args.file:
        with open(args.file) as f:
            for line in f:
                pwd = line.strip()
                if pwd:
                    c = check_password(pwd)
                    status = f"⚠ {c:,} breaches" if c else "✓ Clean"
                    print(f"{pwd[:3]}***: {status}")
    else:
        parser.error("Provide --password or --file")

if __name__ == "__main__":
    main()
