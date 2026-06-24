from pathlib import Path

REPLACEMENTS = {
    "Verified Verified": "Verified",
    "Partially verified Partially verified": "Partially verified",
    "Not implemented Not implemented": "Not implemented",
    "Future improvement Future improvement": "Future improvement",
}

files = [
    Path("02-API-SERVICE/api-endpoints.md"),
    Path("02-API-SERVICE/security-headers.md"),
    Path("03-KONG-GATEWAY/authentication-policy.md"),
]

changed = []

for p in files:
    text = p.read_text(encoding="utf-8", errors="ignore")
    original = text

    for bad, good in REPLACEMENTS.items():
        text = text.replace(bad, good)

    if text != original:
        p.write_text(text, encoding="utf-8")
        changed.append(str(p))

Path("duplicate-status-cleanup-report.txt").write_text(
    "\n".join(changed),
    encoding="utf-8"
)

print("Files checked:", len(files))
print("Files changed:", len(changed))
print("Report created: duplicate-status-cleanup-report.txt")