"""rulal - key quote for TOML files, in Python"""
import sys

def run(args: list[str]) -> int:
    print("rulal: key-quote ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
