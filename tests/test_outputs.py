import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_total_requests():
    """Requirement 2: total_requests matches the actual count."""
    report = _load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Requirement 3: unique_ips matches the actual count."""
    report = _load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Requirement 4: top_path matches the actual most-requested path."""
    report = _load_report()
    assert report["top_path"] == "/index.html"