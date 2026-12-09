import pandas as pd
import numpy as np

# Load data
sales = pd.read_csv("Source_Data/sales_data.csv")
regions = pd.read_csv("Source_Data/region_codes.csv")

# Fix dates
sales['order_date'] = pd.to_datetime(sales['order_date'], format='mixed')

# Make region names uniform
sales['region'] = sales['region'].str.strip().str.capitalize()


# Fill missing numbers with column medians
sales['units_sold'] = sales['units_sold'].fillna(sales['units_sold'].median())
sales['unit_price_usd'] = sales['unit_price_usd'].fillna(sales['unit_price_usd'].median())

# Calculate order_revenue
sales['order_revenue'] = (sales['units_sold'] * sales['unit_price_usd']).round(2)

# Join region_codes.csv
merged = pd.merge(sales, regions, on='region', how='left')

# Fill the region code and territory manager with Unknown Regionj and Unknown Manager at empty place
merged['region_code'] = merged['region_code'].fillna('Unknown Region')

merged['territory_manager'] = merged['territory_manager'].fillna('Unknown Manager')

# Flag rows with unmatched region codes
merged['unmatched_region'] = merged['region_code'] == 'Unknown Region'

# Export cleaned_sales.csv
merged.to_csv("cleaned_sales.csv", index=False)
print("clean_and_merge.py executed successfully.")