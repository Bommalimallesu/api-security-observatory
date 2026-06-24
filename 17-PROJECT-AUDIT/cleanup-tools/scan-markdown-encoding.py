from pathlib import Path

BAD_PATTERNS = [
    "\ufeff",      # UTF-8 BOM
    "\ufffd",      # replacement character
    "\u00e2",      # â
    "\u00c2",      # Â
    "\u00f0",      # ð
    "\u0178",      # Ÿ
    "\u2020",      # dagger often appears in mojibake
    "\u0153",      # œ
    "\u0161",      # š
    "\u2030",      # ‰
    "\u00ac",      # ¬
    "\u00a1",      # ¡
    "\u251c",      # box drawing ├
    "\u2510",      # box drawing ┐
    "\u2514",      # box drawing └
    "\u2500",      # box drawing ─
    "\u2550",      # box drawing ═
    "\u2551",      # box drawing ║
]

SKIP_PARTS = {
    "markdown-backup",
    ".git",
    "__pycache__",
}

out = []
affected_files = 0

files = [
    p for p in Path(".").rglob("*.md")
    if not any(part in str(p) for part in SKIP_PARTS)
]

for p in files:
    try:
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception as e:
        out.append(str(p))
        out.append(f"  READ ERROR: {e}")
        out.append("")
        affected_files += 1
        continue

    hits = []
    for line_no, line in enumerate(lines, 1):
        if any(pattern in line for pattern in BAD_PATTERNS):
            hits.append(f"  Line {line_no}: {line}")

    if hits:
        affected_files += 1
        out.append(str(p))
        out.extend(hits[:30])
        if len(hits) > 30:
            out.append(f"  ... {len(hits) - 30} more affected lines not shown")
        out.append("")

Path("17-PROJECT-AUDIT/reports/markdown-encoding-report.txt").write_text(
    "\n".join(out),
    encoding="utf-8"
)

print("Markdown files scanned:", len(files))
print("Files with real encoding warnings:", affected_files)
print("Report created: 17-PROJECT-AUDIT/reports/markdown-encoding-report.txt")