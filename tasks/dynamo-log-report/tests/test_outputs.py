import json
from pathlib import Path


def test_report_exists():
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_correct():
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["total_requests"] == 6, "incorrect request count"
    assert report["unique_ips"] == 5, "incorrect unique IP count"
    assert report["top_path"] == "/index.html", "incorrect top path"
