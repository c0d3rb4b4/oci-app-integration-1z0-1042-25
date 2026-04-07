from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAST_MOCKS = ROOT / "past-mocks"
INDEX_FILE = PAST_MOCKS / "index.json"


def extract_field(text: str, field_name: str) -> str:
    pattern = rf"^- {re.escape(field_name)}:\s*(.+)$"
    match = re.search(pattern, text, flags=re.MULTILINE)
    return match.group(1).strip() if match else ""


def main() -> int:
    PAST_MOCKS.mkdir(parents=True, exist_ok=True)
    items = []

    for path in sorted(PAST_MOCKS.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
        items.append(
            {
                "file": path.name,
                "title": title_match.group(1).strip() if title_match else path.stem,
                "module": extract_field(text, "Module"),
                "score": extract_field(text, "Score"),
                "created_at": extract_field(text, "Date"),
            }
        )

    INDEX_FILE.write_text(json.dumps({"mocks": items}, indent=2), encoding="utf-8")
    print(f"Wrote {INDEX_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
