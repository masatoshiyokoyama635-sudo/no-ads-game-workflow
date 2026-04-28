"""PC-side cache/search helper template for authorized device data exports."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Authorized local cache search template")
    parser.add_argument("cache", type=Path, help="Path to a local JSONL cache file")
    parser.add_argument("query", nargs="?", default="", help="Search query")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not args.cache.exists():
        raise FileNotFoundError(f"Cache file not found: {args.cache}")

    print("This is a safe template. Add project-specific authorized cache parsing here.")
    print(f"Cache: {args.cache}")
    print(f"Query: {args.query}")


if __name__ == "__main__":
    main()
