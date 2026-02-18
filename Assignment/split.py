import pandas as pd
import os

# Path of your single file
file_path = r"C:\\Users\\Srinivas Ryakala\\Desktop\\data\\business-financial-data-june-2025-quarter.csv"

# Load the file
df = pd.read_csv(file_path)

# Create a folder to store the 5 files
output_folder = r"C:\\Users\\Srinivas Ryakala\\Desktop\\data\\split_files"
os.makedirs(output_folder, exist_ok=True)

# Calculate chunk size
chunk_size = len(df) // 5

# Split into 5 parts
for i in range(5):
    start = i * chunk_size
    end = (i + 1) * chunk_size if i < 4 else len(df)

    chunk = df.iloc[start:end]

    chunk.to_csv(os.path.join(output_folder, f"part_{i+1}.csv"), index=False)

print("Done! 5 files created.")
