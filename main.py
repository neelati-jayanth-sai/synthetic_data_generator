import random
from config import *
from parser.sql_parser import SQLParser
from generator.shard_context import ShardContext
from generator.data_generator import DataGenerator
from writer.file_writer import FileWriter

def main():
    random.seed(RANDOM_SEED)

    print("🔍 Parsing SQL DDLs...")
    parser = SQLParser(DDL_FOLDER, SQL_DIALECT)
    tables = parser.parse()

    print("🧠 Initializing shard context...")
    shard_cols = set()
    for meta in tables.values():
        shard_cols.update(meta["shard_key"])

    shard_context = ShardContext(shard_cols, NUM_SHARDS)

    print("🧪 Generating shard-aware synthetic data...")
    generator = DataGenerator(tables, shard_context, ROWS_PER_SHARD)
    dataframes = generator.generate()

    print("💾 Writing output files...")
    writer = FileWriter(OUTPUT_FOLDER)
    writer.write_csv(dataframes)

    print("✅ Shard-key aware synthetic data generated")

if __name__ == "__main__":
    main()
