import os
import sqlglot
from sqlglot import exp
from parser.sql_preprocessor import extract_and_strip_keys

class SQLParser:
    def __init__(self, ddl_folder: str, dialect: str):
        self.ddl_folder = ddl_folder
        self.dialect = dialect

    def parse(self):
        tables = {}

        for file in os.listdir(self.ddl_folder):
            if not file.endswith(".sql"):
                continue

            with open(os.path.join(self.ddl_folder, file)) as f:
                raw_sql = f.read()

            clean_sql, shard_key, sort_key = extract_and_strip_keys(raw_sql)
            statements = sqlglot.parse(clean_sql, read=self.dialect)

            for stmt in statements:
                if isinstance(stmt, exp.Create):
                    table = stmt.this.name
                    tables[table] = self._extract_metadata(
                        stmt, shard_key, sort_key
                    )

        return tables

    def _extract_metadata(self, stmt, shard_key, sort_key):
        columns = []
        primary_key = []

        for col in stmt.find_all(exp.ColumnDef):
            columns.append((col.name, col.args["kind"].sql()))

        for constraint in stmt.find_all(exp.Constraint):
            if constraint.args.get("kind") == "PRIMARY_KEY":
                primary_key = [c.name for c in constraint.expressions]

        return {
            "columns": columns,
            "primary_key": primary_key,
            "shard_key": shard_key,
            "sort_key": sort_key
        }
