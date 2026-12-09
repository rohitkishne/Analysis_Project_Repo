import pandas as pd

# Load datasets
training = pd.read_csv('Source_Data/training_completions.csv')
sales = pd.read_csv('Source_Data/sales_performance.csv')

# Merge on employee_id using outer join to identify missing reps
merged = pd.merge(sales, training, on='employee_id', how='outer', indicator=True)

# Flag missing reps in a match_status column
merged['match_status'] = merged['_merge'].apply(lambda x: 'Matched' if x == 'both' else 'Missing in one or both datasets')
merged = merged.drop(columns=['_merge'])

# Export merged dataset
merged.to_csv('merged_sales_training.csv', index=False)

print("Merge Script Processed Successfully")