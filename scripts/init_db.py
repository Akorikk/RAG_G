import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import psycopg
from dotenv import load_dotenv
import os

load_dotenv(ROOT / ".env")


def main():
    url = os.getenv("DATABASE_URL", "").strip()
    schema = (ROOT / "infra" / "schema.sql").read_text(encoding="utf-8")
    if not url:
        sys.exit("ERROR: DATABASE_URL is missing from .env")
    if "CREATE TABLE" not in schema:
        sys.exit("ERROR: infra/schema.sql is empty")

    with psycopg.connect(url, connect_timeout=15) as conn:
        conn.execute(schema)
        for table in ("documents", "feedback", "audit_events", "approvals", "chat_messages"):
            if conn.execute("SELECT to_regclass(%s)", (f"public.{table}",)).fetchone()[0] is None:
                sys.exit(f"ERROR: missing table {table}")

    print("SUCCESS: 5 tables verified")


if __name__ == "__main__":
    main()