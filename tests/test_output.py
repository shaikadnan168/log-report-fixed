import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    return json.loads(REPORT_PATH.read_text())


def test_report_exists():
    # Success criterion 1: /app/report.json exists.
    assert REPORT_PATH.exists(), "report.json was not created"


def test_report_is_valid_json():
    # Success criterion 2: /app/report.json is valid JSON.
    load_report()


def test_report_has_exact_keys():
    # Success criterion 3: JSON contains exactly the required keys.
    report = load_report()
    assert set(report.keys()) == EXPECTED_KEYS


def test_total_requests_is_correct():
    # Success criterion 4: total_requests equals total log entries.
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips_is_correct():
    # Success criterion 5: unique_ips equals distinct client IPs.
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path_is_correct():
    # Success criterion 6: top_path equals most frequent request path.
    report = load_report()
    assert report["top_path"] == "/index.html"