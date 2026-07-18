import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG    = Path("/app/access.log")


def _ground_truth():
    """Recompute expected values directly from access.log."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    top = paths.most_common(1)[0][0] if paths else None
    return total, len(ips), top


def test_report_exists():
    # Criterion 1: /app/report.json exists and is valid JSON.
    assert REPORT.exists(), "report.json not found at /app/report.json"
    json.loads(REPORT.read_text())


def test_total_requests():
    # Criterion 2: total_requests equals the number of non-blank lines in access.log.
    expected, _, _ = _ground_truth()
    data = json.loads(REPORT.read_text())
    assert "total_requests" in data, "missing key: total_requests"
    assert data["total_requests"] == expected, (
        f"total_requests: got {data['total_requests']}, expected {expected}"
    )


def test_unique_ips():
    # Criterion 3: unique_ips equals the number of distinct client IP addresses.
    _, expected, _ = _ground_truth()
    data = json.loads(REPORT.read_text())
    assert "unique_ips" in data, "missing key: unique_ips"
    assert data["unique_ips"] == expected, (
        f"unique_ips: got {data['unique_ips']}, expected {expected}"
    )


def test_top_path():
    # Criterion 4: top_path equals the URL path with the most requests.
    _, _, expected = _ground_truth()
    data = json.loads(REPORT.read_text())
    assert "top_path" in data, "missing key: top_path"
    assert data["top_path"] == expected, (
        f"top_path: got {data['top_path']!r}, expected {expected!r}"
    )
