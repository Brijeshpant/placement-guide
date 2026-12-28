"""Check the repository: links between files, Python samples and SQL.

    python3 tools/check.py
"""
import ast
import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []

for page in ROOT.rglob("*.md"):
    if "my" in page.relative_to(ROOT).parts[:1]:
        continue
    text = page.read_text(encoding="utf-8")
    for link in re.findall(r"\]\(([^)#\s]+)", re.sub(r"```.*?```", "", text, flags=re.S)):
        if "://" not in link and not link.startswith("mailto:") and not (page.parent / link).exists():
            errors.append(f"{page.relative_to(ROOT)}: missing {link}")
    for block in re.findall(r"```python\n(.*?)```", text, re.S):
        try:
            ast.parse(block)
        except SyntaxError as e:
            errors.append(f"{page.relative_to(ROOT)}: Python sample: {e}")

sql = re.sub(r"--.*", "", (ROOT / "code/sql_practice.sql").read_text(encoding="utf-8"))
try:
    sqlite3.connect(":memory:").executescript(sql)
except sqlite3.Error as e:
    errors.append(f"sql_practice.sql: {e}")

print("\n".join(errors) or "All checks passed")
sys.exit(bool(errors))
