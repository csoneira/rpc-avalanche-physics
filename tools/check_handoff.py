"""Compatibility entry point; all validation is implemented by the shared kit."""
import argparse
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
_CORE = runpy.run_path(str(ROOT / "DOCUMENTATION/COLLABORATION/check_handoff.py"))


def validate(text, root):
    root = Path(root).resolve()

    def exists(path):
        target = (root / path).resolve()
        return target.is_relative_to(root) and target.is_file()

    return _CORE["validate"](text, handover_path="CONTINUATION.md", exists=exists)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=ROOT / "CONTINUATION.md")
    args = parser.parse_args()
    content = args.file.read_text(encoding="utf-8")
    errors = validate(content, ROOT)
    for error in errors:
        print(error)
    if not errors:
        print(f"Handoff contract PASS ({len(content.split())} words, {len(content.encode('utf-8'))} bytes)")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
