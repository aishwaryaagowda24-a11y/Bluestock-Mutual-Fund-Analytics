import pandas as pd
import glob
import os

# Project data folder
data_path = "../data/raw"

# Store all datasets
datasets = {}

# Load all CSV files
for file_path in glob.glob(os.path.join(data_path, "*.csv")):

    filename = os.path.basename(file_path)

    dataset_name = filename.split("-", 1)[-1].replace(".csv", "")

    df = pd.read_csv(file_path)

    datasets[dataset_name] = df

    print("\nDataset:", dataset_name)
    print("Shape:", df.shape)

print("\nTotal datasets loaded:", len(datasets))