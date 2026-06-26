import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json not found at /app/report.json"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_json_structure():
    """Success criterion 1: /app/report.json exists and contains valid JSON with total_requests, unique_ips, and top_path."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in report, f"missing key: {key}"


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty lines in /app/access.log."""
    report = load_report()
    lines = [
        line
        for line in Path("/app/access.log").read_text().splitlines()
        if line.strip()
    ]
    assert report["total_requests"] == len(lines), (
        f"expected total_requests={len(lines)}, got {report['total_requests']}"
    )


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IP addresses in the log."""
    report = load_report()
    ips = {
        line.split()[0]
        for line in Path("/app/access.log").read_text().splitlines()
        if line.strip()
    }
    assert report["unique_ips"] == len(ips), (
        f"expected unique_ips={len(ips)}, got {report['unique_ips']}"
    )


def test_top_path():
    """Success criterion 4: top_path equals the most frequently requested path in the log."""
    import re
    from collections import Counter

    report = load_report()
    paths = Counter()
    for line in Path("/app/access.log").read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if match:
            paths[match.group(1)] += 1

    expected_top_path = paths.most_common(1)[0][0]
    assert report["top_path"] == expected_top_path, (
        f"expected top_path={expected_top_path!r}, got {report['top_path']!r}"
    )
