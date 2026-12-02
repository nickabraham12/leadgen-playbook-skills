#!/usr/bin/env python3
"""Zip each skill into dist/<skill>.zip for upload to Claude (Settings > Skills)
or for attaching to a release. Run scripts/sync_shared.py first.

    python3 scripts/package_skills.py
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"


def main() -> int:
    DIST.mkdir(exist_ok=True)
    for skill in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()):
        out = DIST / f"{skill.name}.zip"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(skill.rglob("*")):
                if f.is_file():
                    zf.write(f, Path(skill.name) / f.relative_to(skill))
        print(f"dist/{out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
