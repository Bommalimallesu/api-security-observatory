from pathlib import Path

p = Path("README.md")

text = p.read_text(encoding="utf-8-sig", errors="ignore")

replacements = {
    "∩╗┐": "",
    "Γö£ΓöÇΓöÇ": "|--",
    "ΓööΓöÇΓöÇ": "`--",
    "Γöé": "|",
    "ΓöÇ": "-",
}

for bad, good in replacements.items():
    text = text.replace(bad, good)

# Remove any accidental BOM if it exists after replacement
text = text.lstrip("\ufeff")

p.write_text(text, encoding="utf-8")

print("README.md encoding cleanup completed.")