import pandas as pd
import os
import glob

base_dir = "Monthly_CSVs"
files = sorted(glob.glob(os.path.join(base_dir, "*.csv")))
df_list = [pd.read_csv(f) for f in files]
combined = pd.concat(df_list, ignore_index=True)

# Remove duplicates
combined = combined.drop_duplicates()

# Standardize date and numeric types
combined['Date'] = pd.to_datetime(combined['Date'])
numeric_cols = ['Impressions', 'Clicks', 'Spend', 'Conversions']
combined[numeric_cols] = combined[numeric_cols].apply(pd.to_numeric, errors='coerce')

# Fill missing numeric values with column medians
for col in numeric_cols:
    median_val = combined[col].median()
    combined[col] = combined[col].fillna(median_val)

combined.to_csv("combined_cleaned.csv", index=False)
print("combined_cleaned.csv exported successfully.")
