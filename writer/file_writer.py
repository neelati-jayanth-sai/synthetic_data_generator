import os

class FileWriter:
    def __init__(self, output_folder):
        self.output_folder = output_folder
        os.makedirs(self.output_folder, exist_ok=True)

    def write_csv(self, dataframes):
        for table, df in dataframes.items():
            df.to_csv(f"{self.output_folder}/{table}.csv", index=False)
