# app.py - Simple API for API Security Observatory
# Educational example with health checks, request inspection, metrics,
# API risk scoring, structured logging, and security response headers.

from flask import Flask, request, jsonify
import time
import json

from risk_engine import calculate_api_risk

app = Flask(__name__)


@app.after_request
def add_security_headers(response):
    """
    Add basic HTTP security headers to every API response.

    These headers improve API security posture and help reduce
    common OWASP ZAP findings.
    """
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    response.headers["Pragma"] = "no-cache"

    return response


START_TIME = time.time()
REQUEST_COUNT = 0


@app.before_request
def count_requests():
    """
    Increment the request counter before every incoming request.
    """
    global REQUEST_COUNT
    REQUEST_COUNT += 1


def log_risk_event(risk_result, query_string):
    """
    Print structured JSON risk logs for Loki/Grafana.
    """
    print(json.dumps({
        "event_type": "api_risk_score",
        "source": "api-security-observatory",
        "method": request.method,
        "path": request.path,
        "query_string": query_string,
        "risk_score": risk_result["risk_score"],
        "risk_level": risk_result["risk_level"],
        "reasons": risk_result["reasons"],
        "owasp_categories": risk_result.get("owasp_categories", []),
        "timestamp": risk_result["timestamp"]
    }), flush=True)


@app.route("/", methods=["GET"])
def home():
    """
    Root endpoint to verify that the service is reachable.
    """
    return jsonify({
        "service": "API Security Observatory Test API",
        "status": "running"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    """
    Health endpoint used for monitoring.
    """
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/api/echo", methods=["GET", "POST"])
def echo():
    """
    Echo request details back to the caller and include request risk score.
    """
    query_string = request.query_string.decode("utf-8", errors="ignore")
    body = request.get_data(as_text=True) or ""

    risk_result = calculate_api_risk(
        method=request.method,
        path=request.path,
        query_string=query_string,
        body=body,
        headers=dict(request.headers)
    )

    log_risk_event(risk_result, query_string)

    return jsonify({
        "method": request.method,
        "path": request.path,
        "query_string": query_string,
        "body": body[:100],
        "risk": risk_result
    }), 200


@app.route("/api/risk-score", methods=["GET", "POST"])
def risk_score():
    """
    Dedicated API risk scoring endpoint.
    """
    query_string = request.query_string.decode("utf-8", errors="ignore")
    body = request.get_data(as_text=True) or ""

    risk_result = calculate_api_risk(
        method=request.method,
        path=request.path,
        query_string=query_string,
        body=body,
        headers=dict(request.headers)
    )

    log_risk_event(risk_result, query_string)

    return jsonify(risk_result), 200


@app.route("/metrics", methods=["GET"])
def metrics():
    """
    Basic JSON metrics for development and troubleshooting.
    """
    uptime_seconds = round(time.time() - START_TIME, 2)

    return jsonify({
        "requests_total": REQUEST_COUNT,
        "uptime_seconds": uptime_seconds,
        "application": "api-security-observatory"
    }), 200


if __name__ == "__main__":
    print("Starting Flask API on port 5000...", flush=True)

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
