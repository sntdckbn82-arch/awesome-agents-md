"""Print selected templates for review. No files are changed."""
from pathlib import Path
import argparse

PROFILES = ['minimal', 'project', 'research', 'office', 'designer', 'privacy', 'windows', 'macos', 'team', 'personal']

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("profiles", choices=PROFILES, nargs="+")
    args = p.parse_args()
    for name in dict.fromkeys(args.profiles):
        print((Path(__file__).parent / name / "AGENTS.md").read_text(encoding="utf8"))
