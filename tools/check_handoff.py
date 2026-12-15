"""Validate the compact handover contract (Python 3.10+; no extra packages)."""
import argparse
from datetime import datetime
from pathlib import Path
import re
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("Sequence", "Status", "Owner", "Packet", "Base", "Evidence",
          "Summary", "Next", "Handoff")
TRANSITIONS = {
    "READY": ("CHATGPT", "CODEX"),
    "RUNNING": ("CODEX", "CODEX"),
    "EXECUTED": ("CODEX", "CHATGPT"),
    "PARTIAL": ("CODEX", "CHATGPT"),
    "BLOCKED": ("CODEX", "CHATGPT"),
    "INTERRUPTED": ("CODEX", "CHATGPT"),
    "IDLE": ("CHATGPT", "USER"),
}

def validate(text, root):
    errors = []
    if len(text.split()) > 100:
        errors.append("CONTINUATION exceeds 100 words")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines or lines[0] != "# Current handover":
        errors.append("Missing exact handover heading")
    if len(lines) != len(FIELDS) + 1:
        return errors + ["Expected one line for each of the nine fields"]
    values = {}
    for field, line in zip(FIELDS, lines[1:]):
        prefix = field + ": "
        if not line.startswith(prefix) or not line[len(prefix):].strip():
            errors.append(f"Missing or misplaced {field}")
        else:
            values[field] = line[len(prefix):]
    if len(values) != len(FIELDS):
        return errors
    if not re.fullmatch(r"[1-9][0-9]*", values["Sequence"]):
        errors.append("Sequence must be a positive integer")
    if not re.fullmatch(r"[0-9a-f]{40}", values["Base"]):
        errors.append("Base must be a full Git SHA")
    transition = TRANSITIONS.get(values["Status"])
    if transition is None or values["Owner"] != transition[1]:
        errors.append("Invalid status/owner")
    match = re.fullmatch(
        r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2}) \| (CHATGPT|CODEX) -> (CHATGPT|CODEX|USER)",
        values["Handoff"],
    )
    if not match:
        errors.append("Handoff must contain ISO time, author and owner")
    else:
        try:
            timestamp = datetime.fromisoformat(match[1])
            local = timestamp.astimezone(ZoneInfo("Europe/Bucharest"))
            if timestamp.utcoffset() != local.utcoffset():
                errors.append("Handoff offset does not match Europe/Bucharest")
        except ValueError:
            errors.append("Invalid handoff timestamp")
        if transition != (match[2], match[3]):
            errors.append("Handoff author/recipient conflicts with state")
    for field in ("Packet", "Evidence"):
        value = values[field]
        if field == "Packet" and values["Status"] == "IDLE":
            if value != "NONE":
                errors.append("IDLE must use Packet: NONE")
            continue
        link = re.fullmatch(r"\[[^\]]+\]\(([^()\s]+)\)", value)
        if not link:
            errors.append(f"{field} requires one relative Markdown link")
            continue
        path = (root / link[1]).resolve()
        if Path(link[1]).is_absolute() or not path.is_relative_to(root.resolve()) or not path.is_file():
            errors.append(f"{field} link is not a file inside repository")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=ROOT / "CONTINUATION.md")
    args = parser.parse_args()
    content = args.file.read_text(encoding="utf-8")
    errors = validate(content, ROOT)
    for error in errors:
        print(error)
    if not errors:
        print(f"Handoff contract PASS ({len(content.split())} words)")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
