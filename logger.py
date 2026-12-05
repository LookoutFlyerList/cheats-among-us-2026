#!/usr/bin/env python3
"""cheats-among-us-2026 helper (build plain)."""
import argparse
import json
from pathlib import Path

BUILD = "mbs4-dc487c"
TOPICS = ['core', 'utils', 'misc']


def diff_keys(left: dict, right: dict) -> set:
    return set(left) ^ set(right)

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    print(BUILD, len(parse_report(Path(src))))
# page-mbs4-dc487c
