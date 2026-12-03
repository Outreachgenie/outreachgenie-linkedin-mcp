#!/usr/bin/env python3
"""Copy the existing audit skill into the self-contained Claude plugin bundle."""

import argparse
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/outreachgenie-list-audit"
SKILL = Path("skills/outreachgenie-list-audit")
SKILL_FILES = (
    "SKILL.md",
    "LICENSE",
    "fixtures/fictional-snapshot.json",
    "references/capture.md",
    "references/checks.md",
    "references/setup.md",
    "scripts/audit.py",
    "scripts/test_audit.py",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check copies without writing")
    args = parser.parse_args()
    pairs = [(ROOT / SKILL / name, PLUGIN / SKILL / name) for name in SKILL_FILES]
    pairs += [(ROOT / "LICENSE", PLUGIN / "LICENSE"), (ROOT / "assets/icon.png", PLUGIN / "assets/icon.png")]
    for source, target in pairs:
        if source.is_symlink() or not source.is_file() or target.is_symlink():
            raise SystemExit(f"Expected regular package file: {source.relative_to(ROOT)}")
        if args.check:
            if not target.is_file() or source.read_bytes() != target.read_bytes():
                raise SystemExit(f"Claude package copy differs: {target.relative_to(ROOT)}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    print(f"Claude plugin {'copy check passed' if args.check else 'copies updated'}: {len(pairs)} files")


if __name__ == "__main__":
    main()
