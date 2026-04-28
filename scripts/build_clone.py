"""Clone/coexist build script template for authorized APK workflows."""

from __future__ import annotations

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = ROOT / "tools"
WORK_DIR = ROOT / "work"
OUTPUT_DIR = ROOT / "modded_apk"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Authorized coexist APK build workflow template")
    parser.add_argument("apk", type=Path, help="Path to the source APK")
    parser.add_argument("--clone-package", default="com.example.clone", help="Package name for authorized coexist testing")
    parser.add_argument("--with-gadget", action="store_true", help="Include Frida Gadget if you have authorization")
    parser.add_argument("--offsets", type=Path, default=ROOT / "config" / "offsets.local.json")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not args.apk.exists():
        raise FileNotFoundError(f"Source APK not found: {args.apk}")

    WORK_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    print("This is a safe template. Add your own authorized clone-package, patch, rebuild, and signing steps.")
    print(f"Source APK: {args.apk}")
    print(f"Clone package: {args.clone_package}")
    print(f"With Gadget: {args.with_gadget}")
    print(f"Offsets config: {args.offsets}")
    print(f"Tools directory: {TOOLS_DIR}")
    print(f"Work directory: {WORK_DIR}")
    print(f"Output directory: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
