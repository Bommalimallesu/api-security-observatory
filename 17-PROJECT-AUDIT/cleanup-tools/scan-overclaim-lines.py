from pathlib import Path

RISKY_TERMS = [
    "production-ready",
    "Production-ready",
    "full OWASP",
    "Full OWASP",
    "Kubernetes",
    "SIEM",
    "OAuth2",
    "JWT",
    "mTLS",
    "cloud deployment",
    "Cloud deployment",
    "machine learning",
    "Machine learning",
    "email delivery",
]

CLAIM_WORDS = [
    "Verified",
    "verified",
    "Implemented",
    "implemented",
    "Complete",
    "complete",
    "Production",
    "production",
    "full",
    "Full",
    "enterprise",
    "Enterprise",
]

SKIP_PARTS = {
    ".git",
    "__pycache__",
    "markdown-backup",
}

hits = []

files = [
    p for p in Path(".").rglob("*.md")
    if not any(part in str(p) for part in SKIP_PARTS)
]

for path in files:
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()

    for line_number, line in enumerate(lines, 1):
        has_risky_term = any(term in line for term in RISKY_TERMS)
        has_claim_word = any(word in line for word in CLAIM_WORDS)

        if has_risky_term and has_claim_word:
            hits.append(f"{path} | Line {line_number}: {line}")

Path("overclaim-risk-report.txt").write_text(
    "\n".join(hits),
    encoding="utf-8"
)

print("Markdown files scanned:", len(files))
print("High-risk claim lines found:", len(hits))
print("Report created: overclaim-risk-report.txt")