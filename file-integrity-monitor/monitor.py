import argparse
import hashlib
import json
from pathlib import Path


def hash_file(path):
    with open(path, "rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def scan(folder):
    return {str(p.relative_to(folder)): hash_file(p) for p in Path(folder).rglob("*") if p.is_file()}


def compare(old, new):
    for name in sorted(old.keys() | new.keys()):
        if name not in old:
            yield "added", name
        elif name not in new:
            yield "deleted", name
        elif old[name] != new[name]:
            yield "modified", name


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Detect changed files in a folder")
    parser.add_argument("action", choices=["save", "check"])
    parser.add_argument("folder")
    parser.add_argument("--baseline", default="baseline.json", help="keep this outside the folder")
    args = parser.parse_args()

    hashes = scan(args.folder)
    baseline = Path(args.baseline)
    if args.action == "save":
        baseline.write_text(json.dumps(hashes, indent=2))
        print(f"Saved {len(hashes)} files")
    elif not baseline.exists():
        print("No baseline found, run save first")
    else:
        changes = list(compare(json.loads(baseline.read_text()), hashes))
        for change, name in changes:
            print(f"{change}: {name}")
        if not changes:
            print("No changes")
