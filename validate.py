import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
import re

SCHEMA_PATH = Path("output.schema.json")
QUARANTINE_DIR = Path("generated/quarantine")


def validate_digest(digest_path: Path) -> int:
    if not SCHEMA_PATH.exists():
        print(f"Missing schema: {SCHEMA_PATH}")
        return 1
    if not digest_path.exists():
        print(f"Missing digest file: {digest_path}")
        return 1

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    data = json.loads(digest_path.read_text(encoding="utf-8"))

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))

    if not errors:
        print(f"PASS: {digest_path} matches output.schema.json")
        return 0

    QUARANTINE_DIR.mkdir(parents=True, exist_ok=True)
    report_path = QUARANTINE_DIR / f"{digest_path.stem}.errors.json"
    report = [
        {
            "path": "/".join(str(p) for p in err.path) or "<root>",
            "message": err.message,
        }
        for err in errors
    ]
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"FAIL: {len(errors)} schema error(s). Report saved to {report_path}")
    for item in report:
        print(f"  - [{item['path']}] {item['message']}")
    return 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 validate.py generated/digests/YYYY-MM-DD.json")
        sys.exit(1)
    sys.exit(validate_digest(Path(sys.argv[1])))

def normalize_company(name: str) -> str:
    s = name.strip().lower()
    s = re.sub(r'[,\s]+(l\.?l\.?c\.?|inc\.?|corp\.?|co\.?|ltd\.?)$', '', s).strip()
    return re.sub(r'\s+', ' ', s)