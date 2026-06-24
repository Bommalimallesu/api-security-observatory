from pathlib import Path
import re

SKIP_PARTS = {
    "markdown-backup",
    ".git",
    "__pycache__",
}

pattern = re.compile(r'```([a-zA-Z0-9_-]+)\s+id="[^"]+"')

files = [
    p for p in Path(".").rglob("*.md")
    if not any(part in str(p) for part in SKIP_PARTS)
]

changed = []

for p in files:
    text = p.read_text(encoding="utf-8", errors="ignore")
    new_text = pattern.sub(r"```\1", text)

    if new_text != text:
        p.write_text(new_text, encoding="utf-8")
        changed.append(str(p))

Path("markdown-codeblock-id-cleanup-report.txt").write_text(
    "\n".join(changed),
    encoding="utf-8"
)

print("Markdown files scanned:", len(files))
print("Files changed:", len(changed))
print("Report created: markdown-codeblock-id-cleanup-report.txt")