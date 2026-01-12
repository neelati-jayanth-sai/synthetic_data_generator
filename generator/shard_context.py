class ShardContext:
    def __init__(self, shard_key_columns, num_shards):
        self.shard_key_columns = shard_key_columns
        self.num_shards = num_shards
        self.shard_values = list(range(1, num_shards + 1))

    def get_shard_value(self, shard_col):
        return self.shard_values
