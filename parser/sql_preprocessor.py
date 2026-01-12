import re

def extract_and_strip_keys(sql: str):
    shard_keys = []
    sort_keys = []

    shard_match = re.search(
        r"SHARD\s+KEY\s*\(([^)]+)\)",
        sql,
        flags=re.IGNORECASE
    )
    if shard_match:
        shard_keys = [c.strip() for c in shard_match.group(1).split(",")]

    sort_match = re.search(
        r"SORT\s+KEY\s*\(([^)]+)\)",
        sql,
        flags=re.IGNORECASE
    )
    if sort_match:
        sort_keys = [c.strip() for c in sort_match.group(1).split(",")]

    # Remove unsupported clauses before sqlglot parsing
    sql = re.sub(r",?\s*SHARD\s+KEY\s*\([^)]+\)", "", sql, flags=re.I)
    sql = re.sub(r",?\s*SORT\s+KEY\s*\([^)]+\)", "", sql, flags=re.I)

    return sql, shard_keys, sort_keys
