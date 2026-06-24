from pathlib import Path

p = Path("README.md")
text = p.read_text(encoding="utf-8-sig", errors="ignore")

# Remove BOM if present
text = text.replace("∩╗┐", "")
text = text.lstrip("\ufeff")

# Fix corrupted tree characters seen in README
replacements = {
    "â”œâ”€â”€": "|--",
    "â””â”€â”€": "`--",
    "â”‚": "|",
    "Γö£ΓöÇΓöÇ": "|--",
    "ΓööΓöÇΓöÇ": "`--",
    "Γöé": "|",
}

for bad, good in replacements.items():
    text = text.replace(bad, good)

p.write_text(text, encoding="utf-8")
print("README tree encoding fixed.")