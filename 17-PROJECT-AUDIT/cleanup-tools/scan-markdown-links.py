from pathlib import Path
import re
from urllib.parse import unquote

SKIP_PARTS = {
    ".git",
    "__pycache__",
}

LINK_PATTERN = re.compile(r"\[[^\]]+\]\((?!http://|https://|mailto:|#)([^)]+)\)")

missing = []

files = [
    p for p in Path(".").rglob("*.md")
    if not any(part in str(p) for part in SKIP_PARTS)
]

for file_path in files:
    text = file_path.read_text(encoding="utf-8", errors="ignore")

    for match in LINK_PATTERN.finditer(text):
        raw_link = match.group(1).strip()

        # Remove title text if link is like: (path "title")
        link = raw_link.split(" ")[0].strip()

        # Remove anchor part
        link_without_anchor = link.split("#")[0].strip()

        if not link_without_anchor:
            continue

        if link_without_anchor.startswith("data:"):
            continue

        decoded_link = unquote(link_without_anchor)
        target = (file_path.parent / decoded_link).resolve()

        if not target.exists():
            missing.append(f"{file_path} -> {raw_link}")

Path("17-PROJECT-AUDIT/reports/broken-markdown-links-report.txt").write_text(
    "\n".join(missing),
    encoding="utf-8"
)

print("Markdown files scanned:", len(files))
print("Broken internal Markdown links:", len(missing))
print("Report created: 17-PROJECT-AUDIT/reports/broken-markdown-links-report.txt")

if missing:
    print()
    for item in missing:
        print(item)