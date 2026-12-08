#!/usr/bin/env python3
"""Check practice submissions for required test-case sections.
Simple on purpose — beginners should be able to read this."""
import pathlib, sys

REQUIRED = ["precondition", "steps", "test data", "expected result"]
files = list(pathlib.Path("practice/submissions").rglob("TC_*.md"))
if not files:
    print("No test-case submissions found — nothing to check.")
    sys.exit(0)

failed = False
for f in files:
    text = f.read_text(encoding="utf-8").lower()
    missing = [r for r in REQUIRED if r not in text]
    if missing:
        failed = True
        print(f"::error file={f}::Missing sections: {', '.join(missing)}")
    else:
        print(f"OK: {f} has all required sections.")
sys.exit(1 if failed else 0)
