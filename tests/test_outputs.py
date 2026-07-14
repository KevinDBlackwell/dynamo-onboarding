import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Expected values for environment/access.log: 6 request lines, 3 unique
# client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5), and /index.html is the
# most-requested path (3 hits vs 2 for /about.html and 1 for /api/login).
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_saved():
    """instruction.md: 'Save your findings so they can be reviewed.'"""
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests():
    """instruction.md: 'how many requests there were.'"""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, "
        f"got {report.get('total_requests')!r}"
    )


def test_unique_clients():
    """instruction.md: 'the clients involved.'"""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {report.get('unique_ips')!r}"
    )


def test_top_path():
    """instruction.md: 'which pages were popular.'"""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {report.get('top_path')!r}"
    )
