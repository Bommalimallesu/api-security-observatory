from pathlib import Path
import re

p = Path("README.md")

text = p.read_text(encoding="utf-8-sig", errors="ignore")

# Remove possible BOM/mojibake at the start
text = text.replace("∩╗┐", "")
text = text.lstrip("\ufeff")

lines = [
    "## Repository Structure",
    "",
    "```text",
    "api-security-observatory/",
    "|-- README.md",
    "|-- PROJECT-OVERVIEW.md",
    "|-- ARCHITECTURE.md",
    "|-- QUICK-START-GUIDE.md",
    "|-- SECURITY-DISCLAIMER.md",
    "|-- CONTRIBUTING.md",
    "|-- LICENSE",
    "|-- docker-compose.yml",
    "|-- .env.example",
    "|-- .gitignore",
    "|",
    "|-- 01-INFRASTRUCTURE/",
    "|-- 02-API-SERVICE/",
    "|-- 03-KONG-GATEWAY/",
    "|-- 04-OWASP-API-TOP-10-DETECTION/",
    "|-- 05-OBSERVABILITY-STACK/",
    "|-- 06-DETECTION-ENGINEERING/",
    "|-- 07-GRAFANA-DASHBOARDS/",
    "|-- 08-SECURITY-VALIDATION/",
    "|-- 09-COMPLIANCE-REPORTING/",
    "|-- 10-EVIDENCE-VAULT/",
    "|-- 11-AUTOMATION-SCRIPTS/",
    "|-- 12-OPERATIONS-RUNBOOKS/",
    "|-- 13-PROJECT-DOCUMENTATION/",
    "|-- 14-ARCHITECTURE-ASSETS/",
    "|-- 15-TOOLS-VERSION-REFERENCE/",
    "|-- 16-ROADMAP/",
    "`-- 17-PROJECT-AUDIT/",
    "```",
    "",
    "---",
]

clean_structure = "\n".join(lines)

pattern = re.compile(
    r"## Repository Structure\s+```text\s+api-security-observatory/.*?```\s+---",
    re.DOTALL,
)

new_text, count = pattern.subn(clean_structure, text)

if count == 0:
    raise SystemExit("ERROR: Repository Structure block was not found. README was not changed.")

p.write_text(new_text, encoding="utf-8")

print("README Repository Structure block replaced.")
print("Blocks replaced:", count)