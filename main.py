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
    shard_context = ShardContext(NUM_SHARDS)

    print("🧪 Generating shard-aware synthetic data...")
    generator = DataGenerator(
        tables,
        shard_context,
        ROWS_PER_SHARD
    )
    dataframes = generator.generate()

    print("💾 Writing CSV output...")
    writer = FileWriter(OUTPUT_FOLDER)
    writer.write_csv(dataframes)

    print("✅ DONE: Shard-key aware synthetic data generated")

if __name__ == "__main__":
    main()
