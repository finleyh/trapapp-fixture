"""Reads a list of addresses and reports which ones answer."""
import sys


def read_urls(path):
    # One address per line; blank lines and lines starting with a hash are skipped.
    with open(path, encoding="utf-8") as fh:
        return [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]


def main(argv=None):
    urls = read_urls((argv or sys.argv)[-1])
    print(f"{len(urls)} addresses to check; this fixture checks none of them")
    return 0
