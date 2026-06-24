import csv
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
TEXT_REPORT = BASE_DIR / 'security-report.txt'
CSV_REPORT = BASE_DIR / 'security-report.csv'


report_items = [
    {
        'control': 'Docker Stack Startup',
        'status': 'PASS',
        'evidence': 'Docker Compose stack started successfully with API, Kong, Grafana, Loki, Prometheus, and Promtail containers.'
    },
    {
        'control': 'API Gateway Routing',
        'status': 'PASS',
        'evidence': 'Kong Gateway successfully routed authenticated traffic to the Flask API health endpoint.'
    },
    {
        'control': 'API Key Authentication',
        'status': 'PASS',
        'evidence': 'Requests without the required API key are blocked by Kong Gateway.'
    },
    {
        'control': 'Active Blocking - SQL Injection Style Payload',
        'status': 'PASS',
        'evidence': 'UNION payload was blocked and Kong generated a BLOCKER log.'
    },
    {
        'control': 'Active Blocking - Path Traversal Payload',
        'status': 'PASS',
        'evidence': 'Path traversal style payload was blocked by the gateway policy.'
    },
    {
        'control': 'Active Blocking - XSS Style Payload',
        'status': 'PASS',
        'evidence': 'XSS script-tag style payload was blocked by the gateway policy.'
    },
    {
        'control': 'Rate Limiting',
        'status': 'PASS',
        'evidence': 'Repeated requests triggered the Kong rate limiting response in the local lab.'
    },
    {
        'control': 'Prometheus Metrics Exposure',
        'status': 'PASS',
        'evidence': 'Kong exposed Prometheus-compatible metrics including kong_nginx_requests_total.'
    },
    {
        'control': 'Grafana Dashboarding',
        'status': 'PASS',
        'evidence': 'Grafana dashboard and visual security panels were created for the local lab.'
    },
    {
        'control': 'Grafana Alert Rules',
        'status': 'INFO',
        'evidence': 'Grafana alert rules were configured/exported. Notification delivery must be verified separately.'
    },
    {
        'control': 'Email Alert Delivery',
        'status': 'NOT VERIFIED',
        'evidence': 'Email alert delivery is not marked as PASS unless a real Grafana alert email is received and documented.'
    },
    {
        'control': 'Burp Suite Validation',
        'status': 'PASS',
        'evidence': 'Burp Suite was used for manual API request and response validation.'
    },
    {
        'control': 'OWASP ZAP Validation',
        'status': 'PASS',
        'evidence': 'OWASP ZAP was used for local API validation and finding review.'
    },
    {
        'control': 'OWASP API Top 10 Safe Validation',
        'status': 'PARTIAL',
        'evidence': 'API2, API4, and selected active blocking cases were verified. Other categories are simulated or documented.'
    },
    {
        'control': 'Evidence Vault',
        'status': 'PASS',
        'evidence': 'Validation evidence is organized under 10-EVIDENCE-VAULT.'
    }
]


def generate_text_report():
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    lines = []
    lines.append('API Security Observatory - Compliance Style Report')
    lines.append('=' * 60)
    lines.append('Generated At: ' + now)
    lines.append('Scope: Local Docker-based defensive cybersecurity lab')
    lines.append('Status Note: This report is for portfolio and lab validation evidence.')
    lines.append('=' * 60)
    lines.append('')

    for item in report_items:
        lines.append('Control: ' + item['control'])
        lines.append('Status : ' + item['status'])
        lines.append('Evidence: ' + item['evidence'])
        lines.append('-' * 60)

    lines.append('')
    lines.append('Honest Limitations')
    lines.append('-' * 60)
    lines.append('This project is a local lab, not a production SOC platform.')
    lines.append('OWASP API Top 10 validation is safe and partial, not full production coverage.')
    lines.append('Email alert delivery is not verified unless a real alert email was received.')
    lines.append('Active blocking is pattern-based and designed for controlled local validation.')
    lines.append('')

    TEXT_REPORT.write_text('\n'.join(lines), encoding='utf-8')


def generate_csv_report():
    with CSV_REPORT.open('w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['control', 'status', 'evidence']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()

        for item in report_items:
            writer.writerow(item)


def main():
    generate_text_report()
    generate_csv_report()

    print('Compliance reports generated successfully.')
    print('Text report: ' + str(TEXT_REPORT))
    print('CSV report: ' + str(CSV_REPORT))


if __name__ == '__main__':
    main()
