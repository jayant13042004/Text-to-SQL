import sqlite3

import pytest

from app import database


def test_database_creation(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"

    monkeypatch.setattr(
        database.settings,
        "database_path",
        str(db_path)
    )

    database.create_database()

    assert db_path.exists()

    connection = sqlite3.connect(db_path)
    count = connection.execute(
        "SELECT COUNT(*) FROM customers"
    ).fetchone()[0]

    connection.close()

    assert count == 8


def test_read_only_query(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"

    monkeypatch.setattr(
        database.settings,
        "database_path",
        str(db_path)
    )

    database.create_database()

    result = database.execute_query(
        "SELECT COUNT(*) AS total FROM customers"
    )

    assert result["rows"][0]["total"] == 8


def test_write_query_rejected(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"

    monkeypatch.setattr(
        database.settings,
        "database_path",
        str(db_path)
    )

    database.create_database()

    with pytest.raises(sqlite3.Error):
        database.execute_query(
            "DELETE FROM customers"
        )