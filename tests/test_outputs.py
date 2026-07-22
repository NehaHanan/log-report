import json
from pathlib import Path


def load_report():
    with open("/app/report.json", "r") as f:
        return json.load(f)


def test_report_exists():
    """Success criterion 1: The output file exists."""
    assert Path("/app/report.json").exists(), "report.json was not created"


def test_required_keys():
    """Success criterion 2: The report contains the required keys."""
    report = load_report()

    assert "total_requests" in report
    assert "unique_ips" in report
    assert "top_path" in report


def test_total_requests():
    """Success criterion 3: total_requests is correct."""
    report = load_report()

    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 4: unique_ips is correct."""
    report = load_report()

    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 5: top_path is correct."""
    report = load_report()

    assert report["top_path"] == "/index.html"