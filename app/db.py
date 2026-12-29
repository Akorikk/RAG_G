import json
from contextlib import contextmanager
from functools import lru_cache

from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

from app.config import settings


@lru_cache(maxsize=1)
def pool() -> ConnectionPool:
    url = settings().database_url
    if not url:
        raise RuntimeError("DATABASE_URL is missing from .env")
    return ConnectionPool(
        url,
        min_size=1,
        max_size=5,  # keep small on the free plan
        timeout=10,
        kwargs={"row_factory": dict_row, "connect_timeout": 10},
        check=ConnectionPool.check_connection,  # replace dropped connections
        open=True,
    )


@contextmanager
def connection():
    # Commits on success, rolls back on error, then returns to the pool.
    with pool().connection() as conn:
        yield conn


def audit(conn, actor, tenant, action, detail):
    conn.execute(
        "INSERT INTO audit_events (actor,tenant_id,action,detail) VALUES (%s,%s,%s,%s)",
        (actor, tenant, action, json.dumps(detail)),
    )