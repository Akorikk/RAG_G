import uuid

import pytest

from app.db import audit, connection


def count(actor):
    with connection() as conn:
        row = conn.execute(
            "SELECT count(*) AS n FROM audit_events WHERE actor=%s", (actor,)
        ).fetchone()
    return row["n"]


def test_connects():
    with connection() as conn:
        assert conn.execute("SELECT 1 AS ok").fetchone() == {"ok": 1}


def test_rolls_back_on_error():
    actor = f"test-{uuid.uuid4()}"
    with pytest.raises(RuntimeError):
        with connection() as conn:
            audit(conn, actor, "test", "rollback_check", {})
            raise RuntimeError("force a failure")
    assert count(actor) == 0