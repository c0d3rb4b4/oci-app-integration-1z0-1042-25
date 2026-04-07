from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMP_DIR = ROOT / "temp"


def main() -> int:
    title = sys.argv[1] if len(sys.argv) > 1 else "New Mock"
    module = sys.argv[2] if len(sys.argv) > 2 else "mixed"

    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    target = TEMP_DIR / "latest-mock.md"

    now = datetime.now().isoformat(timespec="seconds")
    content = f"""# {title}

- Started: {now}
- Module: {module}

## Instructions
Replace this file with the live transcript of the mock session.

## Q1
Question:

**Answer:**
**Result:**
**Explanation:**
"""

    target.write_text(content, encoding="utf-8")
    print(f"Created {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
