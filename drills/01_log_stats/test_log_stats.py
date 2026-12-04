from log_stats import parse_line, slowest_paths, status_counts

LOGS = [
    "2026-12-04T10:00:01 GET /submissions 200 34ms",
    "2026-12-04T10:00:02 GET /topics 200 120ms",
    "",
    "2026-12-04T10:00:03 GET /goal 503 5ms",
    "2026-12-04T10:00:04 GET /submissions 200 46ms",
    "2026-12-04T10:00:05 GET /recommendations 200 900ms",
    "2026-12-04T10:00:06 GET /topics 429 2ms",
]


def test_parse_line():
    assert parse_line(LOGS[0]) == ("GET", "/submissions", 200, 34)


def test_parse_three_digit_ms():
    assert parse_line(LOGS[1])[3] == 120


def test_status_counts():
    assert status_counts(LOGS) == {200: 4, 503: 1, 429: 1}


def test_status_counts_called_twice_is_independent():
    status_counts(LOGS)
    assert status_counts(["2026-12-04T10:00:01 GET /a 404 1ms"]) == {404: 1}


def test_slowest_paths():
    assert slowest_paths(LOGS, 2) == [("/recommendations", 900.0), ("/topics", 61.0)]
