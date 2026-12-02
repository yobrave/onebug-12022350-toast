import json
import os
import sys
from pathlib import Path

FIELDS = ("chars", "words", "keep")


def tidy(path):
    raw = Path(path).read_text(encoding="utf-8")
    parts = []
    for chunk in raw.split("\n"):
        parts.append(" ".join(chunk.split()))
    return " ".join(x for x in parts if x)


def main():
    src = Path(__file__).resolve().parent / "entry.txt"
    line = tidy(src)
    if len(line) > 600:
        raise SystemExit("toast text over 600 characters")
    spot = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    spot.mkdir(parents=True, exist_ok=True)
    (spot / "entry.txt").write_bytes((line + "\n").encode("utf-8"))
    summary = dict(zip(FIELDS, (len(line), len(line.split()), bool(line))))
    summary["state"] = "ready"
    sys.stdout.write(json.dumps(summary) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
