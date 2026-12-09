import pandas as pd
import os
import glob

base_dir = ""
files = glob.glob(os.path.join(base_dir, "*.csv"))
for f in sorted(files):
    df = pd.read_csv(f)
    print(f"File: {os.path.basename(f)}")
    print(f"Row count: {len(df)}")
    print(f"Data types:\n{df.dtypes}")
    print(f"Duplicate entries: {df.duplicated().sum()}")
    print(f"Missing values:\n{df.isnull().sum()}")
    print("-" * 40)
