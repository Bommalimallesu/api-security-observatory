import re
from datetime import datetime, timezone


def calculate_api_risk(method, path, query_string="", body="", headers=None):
    """
    API Risk Scoring Engine for API Security Observatory.

    Scores each API request from 0 to 100 based on the following security indicators:

    1. HTTP Method Risk
       - GET baseline risk
       - POST / PUT / PATCH state-changing method risk
       - DELETE high-risk method
       - Uncommon HTTP method detection

    2. OWASP API Security Top 10 Coverage
       - API1: Broken Object Level Authorization
       - API2: Broken Authentication
       - API3: Broken Object Property Level Authorization
       - API4: Unrestricted Resource Consumption
       - API5: Broken Function Level Authorization
       - API6: Unrestricted Access to Sensitive Business Flows
       - API7: Server Side Request Forgery
       - API8: Security Misconfiguration
       - API9: Improper Inventory Management
       - API10: Unsafe Consumption of APIs

    3. Injection Indicators
       - SQL injection indicators
       - Cross-site scripting indicators
       - Command injection indicators

    4. Path Traversal and Sensitive File Access
       - ../ traversal attempts
       - Encoded traversal attempts
       - Linux sensitive file access
       - Windows sensitive file access

    5. SSRF Indicators
       - Internal localhost access
       - Cloud metadata endpoint access
       - Callback / redirect / webhook URL abuse
       - Dangerous URL schemes

    6. Authentication Context
       - Direct API key headers
       - Kong consumer identity headers
       - Missing authentication context

    7. Resource Abuse Indicators
       - Large query strings
       - Large request bodies
       - Excessive limit / page size parameters
       - Bulk export / download behavior

    Return fields:
       - risk_score: integer from 0 to 100
       - risk_level: LOW / MEDIUM / HIGH / CRITICAL
       - reasons: list of detection reasons
       - owasp_categories: list of mapped OWASP API Top 10 categories
       - timestamp: UTC timestamp
    """

    headers = headers or {}
    risk_score = 0
    reasons = []
    owasp_categories = []

    # Normalize request values safely
    method = (method or "").upper()
    path = path or ""
    query_string = query_string or ""
    body = body or ""

    combined_input = f"{path} {query_string} {body}".lower()

    normalized_headers = {
        str(header_name).lower(): str(header_value)
        for header_name, header_value in headers.items()
    }

    # ---------------------------------------------------------------------
    # HTTP Method Risk
    # ---------------------------------------------------------------------
    if method == "GET":
        risk_score += 5
        reasons.append("Normal GET request baseline risk")

    elif method in ["POST", "PUT", "PATCH"]:
        risk_score += 10
        reasons.append("State-changing HTTP method used")

    elif method == "DELETE":
        risk_score += 20
        reasons.append("High-risk DELETE method used")
        owasp_categories.append("API5: Broken Function Level Authorization")

    else:
        risk_score += 15
        reasons.append("Uncommon HTTP method used")
        owasp_categories.append("API8: Security Misconfiguration")

    # ---------------------------------------------------------------------
    # API1: Broken Object Level Authorization
    # ---------------------------------------------------------------------
    bola_patterns = [
        r"user_id=\d+",
        r"userid=\d+",
        r"account_id=\d+",
        r"accountid=\d+",
        r"customer_id=\d+",
        r"customerid=\d+",
        r"tenant_id=\d+",
        r"tenantid=\d+",
        r"object_id=\d+",
        r"objectid=\d+",
        r"invoice_id=\d+",
        r"order_id=\d+",
        r"/users/\d+",
        r"/accounts/\d+",
        r"/customers/\d+",
        r"/tenants/\d+",
        r"/orders/\d+",
        r"/invoices/\d+",
    ]

    for pattern in bola_patterns:
        if re.search(pattern, combined_input):
            risk_score += 15
            reasons.append("Object identifier access pattern detected")
            owasp_categories.append("API1: Broken Object Level Authorization")
            break

    # ---------------------------------------------------------------------
    # API2: Broken Authentication
    # ---------------------------------------------------------------------
    auth_attack_patterns = [
        "token=",
        "jwt=",
        "bearer ",
        "authorization:",
        "password=",
        "passwd=",
        "credential=",
        "sessionid=",
        "session_id=",
        "access_token=",
        "refresh_token=",
        "api_key=",
    ]

    for pattern in auth_attack_patterns:
        if pattern in combined_input:
            risk_score += 15
            reasons.append("Authentication token or credential exposure pattern detected")
            owasp_categories.append("API2: Broken Authentication")
            break

    auth_context_headers = [
        "apikey",
        "x-api-key",
        "x-consumer-id",
        "x-consumer-username",
        "x-credential-identifier",
        "x-consumer-custom-id",
    ]

    if any(header in normalized_headers for header in auth_context_headers):
        reasons.append("Authenticated request context present")
    else:
        risk_score += 20
        reasons.append("Missing authentication context")
        owasp_categories.append("API2: Broken Authentication")

    # ---------------------------------------------------------------------
    # API3: Broken Object Property Level Authorization
    # ---------------------------------------------------------------------
    sensitive_property_patterns = [
        "isadmin=true",
        "is_admin=true",
        "admin=true",
        "role=admin",
        "role=superuser",
        "role=root",
        "permission=admin",
        "privilege=admin",
        "access_level=admin",
        "balance=",
        "credit_limit=",
        "salary=",
        "ssn=",
        "is_verified=true",
        "approved=true",
    ]

    for pattern in sensitive_property_patterns:
        if pattern in combined_input:
            risk_score += 20
            reasons.append("Sensitive object property manipulation pattern detected")
            owasp_categories.append("API3: Broken Object Property Level Authorization")
            break

    # ---------------------------------------------------------------------
    # API4: Unrestricted Resource Consumption
    # ---------------------------------------------------------------------
    resource_abuse_patterns = [
        "limit=10000",
        "limit=9999",
        "page_size=10000",
        "pagesize=10000",
        "size=10000",
        "per_page=10000",
        "download=true",
        "export=true",
        "bulk=true",
        "all=true",
        "include_all=true",
    ]

    for pattern in resource_abuse_patterns:
        if pattern in combined_input:
            risk_score += 20
            reasons.append("Potential unrestricted resource consumption pattern detected")
            owasp_categories.append("API4: Unrestricted Resource Consumption")
            break

    if len(query_string) > 300:
        risk_score += 15
        reasons.append("Long query string detected")
        owasp_categories.append("API4: Unrestricted Resource Consumption")

    if len(body) > 1000:
        risk_score += 15
        reasons.append("Large request body detected")
        owasp_categories.append("API4: Unrestricted Resource Consumption")

    # ---------------------------------------------------------------------
    # API5: Broken Function Level Authorization
    # ---------------------------------------------------------------------
    function_level_patterns = [
        "/admin",
        "/internal",
        "/manage",
        "/management",
        "/debug",
        "/config",
        "/settings",
        "/users/delete",
        "/user/delete",
        "/delete-user",
        "action=delete",
        "action=disable",
        "action=promote",
        "action=make_admin",
        "admin_action=",
    ]

    for pattern in function_level_patterns:
        if pattern in combined_input:
            risk_score += 20
            reasons.append("Privileged function access pattern detected")
            owasp_categories.append("API5: Broken Function Level Authorization")
            break

    # ---------------------------------------------------------------------
    # API6: Unrestricted Access to Sensitive Business Flows
    # ---------------------------------------------------------------------
    business_flow_patterns = [
        "coupon=free100",
        "coupon=admin",
        "discount=100",
        "discount=999",
        "transfer_amount=999999",
        "amount=999999",
        "checkout=true",
        "bulk_purchase=true",
        "otp_attempt=999",
        "otp=000000",
        "reset_password=true",
        "giftcard=unlimited",
        "redeem=true",
        "wallet_transfer=true",
    ]

    for pattern in business_flow_patterns:
        if pattern in combined_input:
            risk_score += 20
            reasons.append("Sensitive business flow abuse pattern detected")
            owasp_categories.append("API6: Unrestricted Access to Sensitive Business Flows")
            break

    # ---------------------------------------------------------------------
    # API7: Server Side Request Forgery
    # ---------------------------------------------------------------------
    ssrf_patterns = [
        "url=http://",
        "url=https://",
        "callback=http://",
        "callback=https://",
        "redirect=http://",
        "redirect=https://",
        "webhook=http://",
        "webhook=https://",
        "localhost",
        "127.0.0.1",
        "0.0.0.0",
        "169.254.169.254",
        "metadata.google.internal",
        "file://",
        "gopher://",
    ]

    for pattern in ssrf_patterns:
        if pattern in combined_input:
            risk_score += 25
            reasons.append("Server-side request forgery indicator detected")
            owasp_categories.append("API7: Server Side Request Forgery")
            break

    # ---------------------------------------------------------------------
    # API8: Security Misconfiguration
    # ---------------------------------------------------------------------
    sql_patterns = [
    r"\bunion\s+select\b",
    r"\bselect\s+.+\bfrom\b",
    r"\binsert\s+into\b",
    r"\bdrop\s+table\b",
    r"\bdelete\s+from\b",
    r"\bupdate\s+.+\bset\b",
    r"\bor\s+1=1\b",
    r"\band\s+1=1\b",
    r"information_schema",
    r"--",
    r";--",
    r"\/\*",
    r"\*\/",
    ]

    for pattern in sql_patterns:
        if re.search(pattern, combined_input):
            risk_score += 25
            reasons.append("SQL injection indicator detected")
            owasp_categories.append("API8: Security Misconfiguration")
            break

    xss_patterns = [
        "<script",
        "</script>",
        "javascript:",
        "onerror=",
        "onload=",
        "onclick=",
        "alert(",
        "document.cookie",
        "<img",
        "<svg",
    ]

    for pattern in xss_patterns:
        if pattern in combined_input:
            risk_score += 25
            reasons.append("Cross-site scripting indicator detected")
            owasp_categories.append("API8: Security Misconfiguration")
            break

    command_patterns = [
        "cat ",
        "curl ",
        "wget ",
        "whoami",
        "id ",
        "uname",
        "cmd.exe",
        "powershell",
        "bash",
        "sh ",
        "nc ",
        "netcat",
        "/bin/sh",
        "/bin/bash",
        "&&",
        "||",
        ";",
        "`",
        "$(",
    ]

    for pattern in command_patterns:
        if pattern in combined_input:
            risk_score += 30
            reasons.append("Command injection indicator detected")
            owasp_categories.append("API8: Security Misconfiguration")
            break

    misconfiguration_patterns = [
        "debug=true",
        "verbose=true",
        "trace=true",
        "stacktrace=true",
        "config=true",
        "env=true",
        ".env",
        "server-status",
        "actuator",
        "phpinfo",
    ]

    for pattern in misconfiguration_patterns:
        if pattern in combined_input:
            risk_score += 20
            reasons.append("Security misconfiguration exposure pattern detected")
            owasp_categories.append("API8: Security Misconfiguration")
            break

    traversal_patterns = [
        "../",
        "..\\",
        "%2e%2e",
        "%252e%252e",
        "/etc/passwd",
        "/etc/shadow",
        "boot.ini",
        "win.ini",
        "system32",
        "windows/system32",
    ]

    for pattern in traversal_patterns:
        if pattern in combined_input:
            risk_score += 30
            reasons.append("Path traversal or sensitive file access attempt detected")
            owasp_categories.append("API1: Broken Object Level Authorization")
            owasp_categories.append("API8: Security Misconfiguration")
            break

    # ---------------------------------------------------------------------
    # API9: Improper Inventory Management
    # ---------------------------------------------------------------------
    inventory_patterns = [
        "/v0/",
        "/v1/",
        "/beta",
        "/alpha",
        "/old",
        "/legacy",
        "/deprecated",
        "/test",
        "/staging",
        "/dev",
        "version=v0",
        "version=v1",
        "api_version=v1",
        "debug=true",
        "swagger",
        "swagger.json",
        "openapi",
        "openapi.json",
        "api-docs",
        "internal=true",
    ]

    for pattern in inventory_patterns:
        if pattern in combined_input:
            risk_score += 15
            reasons.append("Deprecated, debug, or undocumented API inventory pattern detected")
            owasp_categories.append("API9: Improper Inventory Management")
            break

    # ---------------------------------------------------------------------
    # API10: Unsafe Consumption of APIs
    # ---------------------------------------------------------------------
    unsafe_api_patterns = [
        "callback_url=",
        "external_url=",
        "third_party_url=",
        "provider_url=",
        "integration_url=",
        "webhook_url=",
        "supplier_url=",
        "partner_api=",
        "remote_api=",
        "import_url=",
    ]

    for pattern in unsafe_api_patterns:
        if pattern in combined_input:
            risk_score += 15
            reasons.append("Unsafe external API consumption pattern detected")
            owasp_categories.append("API10: Unsafe Consumption of APIs")
            break

    # Remove duplicate OWASP categories while preserving order
    owasp_categories = list(dict.fromkeys(owasp_categories))

    # Cap score at 100
    risk_score = min(risk_score, 100)

    # Risk level mapping
    if risk_score >= 80:
        risk_level = "CRITICAL"
    elif risk_score >= 60:
        risk_level = "HIGH"
    elif risk_score >= 30:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons,
        "owasp_categories": owasp_categories,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
