import os
import sqlglot
from sqlglot import exp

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
                sql = f.read()

            statements = sqlglot.parse(sql, read=self.dialect)

            for stmt in statements:
                if isinstance(stmt, exp.Create):
                    table = stmt.this.name
                    tables[table] = self._extract_metadata(stmt)

        return tables

    def _extract_metadata(self, stmt):
        columns = []
        primary_key = []
        shard_key = []
        sort_key = []

        for col in stmt.find_all(exp.ColumnDef):
            columns.append((col.name, col.args["kind"].sql()))

        for constraint in stmt.find_all(exp.Constraint):
            kind = constraint.args.get("kind")

            if kind == "PRIMARY_KEY":
                primary_key = [c.name for c in constraint.expressions]

            elif kind == "SHARD_KEY":
                shard_key = [c.name for c in constraint.expressions]

            elif kind == "SORT_KEY":
                sort_key = [c.name for c in constraint.expressions]

        return {
            "columns": columns,
            "primary_key": primary_key,
            "shard_key": shard_key,
            "sort_key": sort_key
        }
