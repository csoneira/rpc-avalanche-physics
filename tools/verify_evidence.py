"""Check committed scientific evidence and optionally original external ZIP hashes."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def under(root, relative):
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"Path outside evidence root: {relative}")
    return path

def check(path, expected, size=None):
    if not path.is_file():
        return f"MISSING {path}"
    if size is not None and path.stat().st_size != size:
        return f"SIZE MISMATCH {path}"
    if sha256(path) != expected:
        return f"HASH MISMATCH {path}"
    return None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-dir", type=Path, help="directory containing original ZIPs")
    args = parser.parse_args()
    errors = []
    count = 0
    index = json.loads((ROOT / "docs/coordination/archive_source_hashes.json").read_text())
    for item in index["files"]:
        failure = check(under(ROOT, item["path"]), item["sha256"])
        if failure:
            errors.append(failure)
        count += 1
    for manifest in sorted((ROOT / "docs/reports").glob("*/SHA256SUMS")):
        for line in manifest.read_text().splitlines():
            if not line.strip():
                continue
            digest, name = line.split(maxsplit=1)
            failure = check(under(manifest.parent, name.removeprefix("*")), digest)
            if failure:
                errors.append(failure)
            count += 1
    print(f"Committed source/report checksum entries: {count}; failures: {len(errors)}")
    if args.archive_dir is not None:
        inventory = json.loads((ROOT / "docs/coordination/archive_inventory.json").read_text())
        archive_errors = []
        for item in inventory["archives"]:
            path = under(args.archive_dir, item["filename"])
            failure = check(path, item["sha256"], item["bytes"])
            if failure:
                archive_errors.append(failure)
        print(f"External archives: {len(inventory['archives'])}; failures: {len(archive_errors)}")
        errors.extend(archive_errors)
    else:
        print("External ZIP availability not checked; no raw-data parity claim.")
    for failure in errors:
        print(failure)
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
