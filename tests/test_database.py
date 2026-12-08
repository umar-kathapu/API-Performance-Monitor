import sqlite3
from app.database import init_db, save_metric, get_metrics


def test_database_operations():
    init_db()

    test_metric = {
        "url": "https://example.com",
        "method": "GET",
        "status_code": 200,
        "response_time": 125.5,
        "success": True,
        "error": None,
        "checked_at": "2026-12-08T10:00:00"
    }

    save_metric(test_metric)

    records = get_metrics()

    assert len(records) > 0
    assert records[0]["url"] == "https://example.com"
    assert records[0]["status_code"] == 200
    assert records[0]["success"] == 1