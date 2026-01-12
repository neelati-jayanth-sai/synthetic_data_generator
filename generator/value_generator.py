import random
from faker import Faker

fake = Faker()

class ValueGenerator:
    @staticmethod
    def generate(dtype: str, row_id: int):
        dtype = dtype.upper()

        if "INT" in dtype:
            return row_id

        if "DECIMAL" in dtype or "NUMERIC" in dtype:
            return round(random.uniform(10, 5000), 2)

        if "STRING" in dtype or "VARCHAR" in dtype:
            return fake.word()

        if "BOOLEAN" in dtype:
            return random.choice([True, False])

        if "DATE" in dtype:
            return fake.date_between(start_date="-2y", end_date="today")

        if "TIMESTAMP" in dtype:
            return fake.date_time_between(start_date="-2y", end_date="now")

        return None
