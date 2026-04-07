from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAST_MOCKS = ROOT / "past-mocks"
INDEX_FILE = PAST_MOCKS / "index.json"


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def ensure_index() -> dict:
    PAST_MOCKS.mkdir(parents=True, exist_ok=True)
    if not INDEX_FILE.exists():
        INDEX_FILE.write_text(
            json.dumps({"mocks": []}, indent=2),
            encoding="utf-8",
        )
    return json.loads(INDEX_FILE.read_text(encoding="utf-8"))


def save_mock(title: str, module: str, score: str, content: str) -> Path:
    index = ensure_index()

    now = datetime.now()
    stamp = now.strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"{stamp}_{slugify(title)}.md"
    path = PAST_MOCKS / filename

    body = f"""# {title}

- Date: {now.isoformat(timespec='seconds')}
- Module: {module}
- Score: {score}

---

{content}
"""
    path.write_text(body, encoding="utf-8")

    index["mocks"].append(
        {
            "file": filename,
            "title": title,
            "module": module,
            "score": score,
            "created_at": now.isoformat(timespec="seconds"),
        }
    )
    INDEX_FILE.write_text(json.dumps(index, indent=2), encoding="utf-8")
    return path


def main() -> int:
    if len(sys.argv) < 5:
        print(
            "Usage: python scripts/save_mock_result.py "
            "<title> <module> <score> <content_file>"
        )
        return 1

    title = sys.argv[1]
    module = sys.argv[2]
    score = sys.argv[3]
    content_file = Path(sys.argv[4])

    if not content_file.exists():
        print(f"Content file not found: {content_file}")
        return 2

    content = content_file.read_text(encoding="utf-8")
    saved = save_mock(title=title, module=module, score=score, content=content)
    print(f"Saved to {saved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
