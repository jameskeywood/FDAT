from pathlib import Path

import duckdb

DATABASE_PATH = Path("data/analytics.duckdb")


def get_connection() -> duckdb.DuckDBPyConnection:
    """Create a connection to the local DuckDB database."""
    return duckdb.connect(str(DATABASE_PATH))


def query(sql: str, params: tuple = ()) -> list[dict]:
    """
    Execute a SQL query and return the results as a list of dictionaries.
    """
    with get_connection() as conn:
        result = conn.execute(sql, params)

        columns = [column[0] for column in result.description]
        rows = result.fetchall()

    return [
        dict(zip(columns, row))
        for row in rows
    ]

