import kagglehub
import pandas as pd
import os

# Download dataset
path = kagglehub.dataset_download("jillanisofttech/updated-resume-dataset")

print("Dataset Path:", path)

# Show files
files = os.listdir(path)
print("Files:", files)

# Find CSV file
csv_file = [f for f in files if f.endswith(".csv")][0]

# Read CSV
df = pd.read_csv(os.path.join(path, csv_file))

# Print columns
print("\nColumns:")
print(df.columns)

# Print first 5 rows
print("\nFirst 5 Rows:")
print(df.head())