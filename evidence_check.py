"""Check whether local source references in a structured agent report resolve."""
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys
from reasoning import validate

REFERENCE = re.compile(r"([^:\\]+):([1-9][0-9]{0,8})(?:-([1-9][0-9]{0,8}))?")
MAX_BYTES = 2_000_000

def check_reference(reference, root):
    match = REFERENCE.fullmatch(reference)
    if not match:
        return "expected relative/path:line or relative/path:start-end"
    path_text, start, end = match.groups()
    path = PurePosixPath(path_text)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        return "path must remain inside the source root"
    start, end = int(start), int(end or start)
    if end < start:
        return "line range is reversed"
    try:
        target = (root / path).resolve(strict=True)
        if not target.is_relative_to(root):
            return "path escapes source root"
        if not target.is_file():
            return "not a regular file"
        with target.open("rb") as stream:
            data = stream.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            return "file exceeds size limit"
        if b"\x00" in data:
            return "binary file"
        count = len(data.decode("utf-8").splitlines())
    except (OSError, UnicodeError, RuntimeError, ValueError):
        return "file missing or unreadable as UTF-8"
    if end > count:
        return "line range exceeds file length"
    return None

def audit(report, root):
    errors = validate(report)
    if errors:
        return {"references_checked": 0, "failures": errors}
    root = Path(root).resolve()
    if not root.is_dir():
        return {"references_checked": 0, "failures": ["source root is not a directory"]}
    failures = []
    checked = 0
    for index, claim in enumerate(report["claims"]):
        for ref_index, reference in enumerate(claim["evidence"]):
            checked += 1
            reason = check_reference(reference, root)
            if reason:
                failures.append(f"claims[{index}].evidence[{ref_index}]: {reason}")
    return {"references_checked": checked, "failures": failures}

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--require-references", action="store_true")
    args = parser.parse_args(argv)
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"))
        result = audit(report, args.root)
    except (OSError, ValueError) as exc:
        result = {"references_checked": 0, "failures": [str(exc)]}
    if args.require_references and not result["references_checked"]:
        result["failures"].append("at least one reference required")
    print(json.dumps(result, indent=2))
    return int(bool(result["failures"]))

if __name__ == "__main__":
    raise SystemExit(main())
