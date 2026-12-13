"""Lightweight checks; run with ``py test_tracker.py``."""

from datetime import datetime, timedelta, timezone

from tracker import calculate_minutes, sum_minutes_by_task


def test_calculate_minutes() -> None:
    start = datetime(2026, 12, 13, 10, 0, tzinfo=timezone.utc)
    assert calculate_minutes(start, start + timedelta(seconds=125)) == 2
    assert calculate_minutes(start, start + timedelta(seconds=59)) == 0


def test_sum_minutes_by_task() -> None:
    entries = [
        {"date": "2026-12-13", "task": "math", "minutes": "20"},
        {"date": "2026-12-13", "task": "reading", "minutes": "15"},
        {"date": "2026-12-13", "task": "math", "minutes": "10"},
        {"date": "2026-12-12", "task": "math", "minutes": "99"},
    ]
    assert sum_minutes_by_task(entries, "2026-12-13") == {
        "math": 30,
        "reading": 15,
    }


if __name__ == "__main__":
    test_calculate_minutes()
    test_sum_minutes_by_task()
    print("All checks passed.")
