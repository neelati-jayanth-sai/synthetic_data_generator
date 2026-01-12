import pandas as pd
from generator.value_generator import ValueGenerator

class DataGenerator:
    def __init__(
        self,
        tables_metadata: dict,
        shard_context,
        rows_per_shard: int
    ):
        self.tables_metadata = tables_metadata
        self.shard_context = shard_context
        self.rows_per_shard = rows_per_shard

    def generate(self):
        dataframes = {}

        for table, meta in self.tables_metadata.items():
            rows = []
            row_id = 1

            shard_cols = meta["shard_key"]
            sort_cols = meta["sort_key"]

            for shard_value in self.shard_context.shard_values:
                for i in range(self.rows_per_shard):
                    row = {}

                    for col, dtype in meta["columns"]:
                        if col in shard_cols:
                            row[col] = shard_value

                        elif col in sort_cols:
                            row[col] = i + 1  # ordered per shard

                        else:
                            row[col] = ValueGenerator.generate(dtype, row_id)

                    rows.append(row)
                    row_id += 1

            dataframes[table] = pd.DataFrame(rows)

        return dataframes
