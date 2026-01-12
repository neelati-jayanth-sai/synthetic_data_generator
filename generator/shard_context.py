class ShardContext:
    def __init__(self, num_shards: int):
        self.shard_values = list(range(1, num_shards + 1))
