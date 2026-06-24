from pathlib import Path

SKIP_PARTS = {
    "markdown-backup",
    ".git",
    "__pycache__",
}

REPLACEMENTS = {
    "\ufeff": "",

    # Remaining corrupted arrows / symbols
    "â†“": "v",
    "â–¶": "->",
    "â”¬": "+",
    "âš\xa0ï¸\x8f": "Partially verified",
    "âš ï¸": "Partially verified",

    # Common mojibake cleanup
    "â†’": "->",
    "â€”": "-",
    "â€“": "-",
    "â€˜": "'",
    "â€™": "'",
    "â€œ": '"',
    "â€": '"',
    "âœ…": "Verified",
    "âŒ": "Not implemented",
    "Â": "",

    # Tree/box drawing remnants
    "â”œâ”€â”€": "+--",
    "â””â”€â”€": "`--",
    "â”‚": "|",
    "â”€": "-",
    "â”Œ": "+",
    "â”": "+",
    "â”˜": "+",
}

files = [
    p for p in Path(".").rglob("*.md")
    if not any(part in str(p) for part in SKIP_PARTS)
]

changed = []

for p in files:
    text = p.read_text(encoding="utf-8", errors="replace")
    original = text

    for bad, good in REPLACEMENTS.items():
        text = text.replace(bad, good)

    if text != original:
        p.write_text(text, encoding="utf-8")
        changed.append(str(p))

Path("markdown-cleanup-changed-files.txt").write_text(
    "\n".join(changed),
    encoding="utf-8"
)

print("Markdown files scanned:", len(files))
print("Markdown files changed:", len(changed))
print("Changed files report: markdown-cleanup-changed-files.txt")