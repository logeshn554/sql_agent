"""SQL validation service using SQLGlot.

Provides a `validate_sql` function that parses the SQL and checks against disallowed
constructs. Returns a dict with `valid` bool and optional `error` message.
"""

from typing import Tuple
import sqlglot
from sqlglot.errors import ParseError

# Blacklist of forbidden keywords (case‑insensitive)
_FORBIDDEN_TOKENS = {
    "DROP",
    "DELETE",
    "UPDATE",
    "INSERT",
    "TRUNCATE",
    "ALTER",
    "CREATE",
    "UNION ALL",
    "UNION",
    "REPLACE",
    "MERGE",
}

def _contains_forbidden(sql: str) -> Tuple[bool, str | None]:
    upper_sql = sql.upper()
    for token in _FORBIDDEN_TOKENS:
        if token in upper_sql:
            return True, f"Forbidden token detected: {token}"
    return False, None


def validate_sql(sql: str) -> dict:
    """Validate a SQL statement.

    Returns a dict ``{"valid": bool, "error": str | None}``.
    """
    # 1. Basic parse check
    try:
        sqlglot.parse_one(sql)
    except ParseError as exc:
        return {"valid": False, "error": f"Parse error: {exc}"}

    # 2. Forbidden token check
    forbidden, msg = _contains_forbidden(sql)
    if forbidden:
        return {"valid": False, "error": msg}

    # 3. Ensure the statement is a SELECT (or WITH) query
    try:
        tree = sqlglot.parse_one(sql)
        if tree.key not in {"select", "with"}:
            return {"valid": False, "error": "Only SELECT/ WITH queries are allowed"}
    except Exception:
        # fallback – already parsed earlier
        pass

    return {"valid": True, "error": None}
