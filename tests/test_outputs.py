import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    return json.loads(REPORT_PATH.read_text())


def test_report_exists_and_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests_correct():
    """Criterion 2: total_requests equals the number of log lines (6)."""
    data = _load_report()
    assert "total_requests" in data, "missing key: total_requests"
    assert data["total_requests"] == 6, (
        f"expected total_requests == 6, got {data['total_requests']!r}"
    )


def test_unique_ips_correct():
    """Criterion 3: unique_ips equals the count of distinct client IPs (3)."""
    data = _load_report()
    assert "unique_ips" in data, "missing key: unique_ips"
    assert data["unique_ips"] == 3, (
        f"expected unique_ips == 3, got {data['unique_ips']!r}"
    )


def test_top_path_correct():
    """Criterion 4: top_path is the most-requested path ('/index.html')."""
    data = _load_report()
    assert "top_path" in data, "missing key: top_path"
    assert data["top_path"] == "/index.html", (
        f"expected top_path == '/index.html', got {data['top_path']!r}"
    )
