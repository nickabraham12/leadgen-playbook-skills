#!/usr/bin/env python3
"""Copy the files in shared/ into every skill's references/ folder.

Each skill folder has to work on its own (people install single skills), so the
shared references are duplicated into each one. Edit the files in shared/ only,
then run this script.

    python3 scripts/sync_shared.py          # copy shared/ into every skill
    python3 scripts/sync_shared.py --check  # exit 1 if any copy is out of date
"""
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / "shared"
SKILLS = ROOT / "skills"


def main() -> int:
    check = "--check" in sys.argv[1:]
    shared_files = sorted(SHARED.glob("*.md"))
    stale = []
    for skill in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()):
        refs = skill / "references"
        refs.mkdir(exist_ok=True)
        for src in shared_files:
            dst = refs / src.name
            if dst.exists() and filecmp.cmp(src, dst, shallow=False):
                continue
            stale.append(dst.relative_to(ROOT))
            if not check:
                shutil.copyfile(src, dst)
    if check:
        if stale:
            print("Out of date (run scripts/sync_shared.py):")
            for p in stale:
                print(f"  {p}")
            return 1
        print("All skill references match shared/.")
        return 0
    print(f"Updated {len(stale)} file(s)." if stale else "Nothing to update.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
