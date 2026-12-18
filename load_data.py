"""Import the earthquake CSV. Use --reset-records only to discard local row changes."""

import argparse
from contextlib import closing
from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table

CSV_FILE = Path(__file__).parent / "DATA" / "raw.csv"


def prepare_database(reset=False):
    """Make user and data tables on the first run. Preserve edits by default."""
    with closing(connect_database()) as conn:
        create_user_table(conn)
        exists = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='records'"
        ).fetchone()
        if reset or not exists:
            load_csv(conn, CSV_FILE)
        return count_records(conn)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reset-records", action="store_true",
                        help="Replace the records table with the current CSV and discard local edits.")
    args = parser.parse_args()
    print(f"Quake Watch database ready. {prepare_database(args.reset_records)} records.")
