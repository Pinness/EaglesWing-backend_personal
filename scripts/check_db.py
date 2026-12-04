"""Check that the configured PostgreSQL database accepts a connection.

Run this from the project root after activating the virtual environment:

    python scripts/check_db.py
"""

import sys
from pathlib import Path

from sqlalchemy import text

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.db.session import engine


def main() -> int:
    """Open one database connection and run a simple query."""
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("Connection successful:", result.scalar())
    except Exception as exc:
        print("Connection failed:", exc)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
