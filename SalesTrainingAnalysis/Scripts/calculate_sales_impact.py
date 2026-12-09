import pandas as pd

# Load merged data
df = pd.read_csv('merged_sales_training.csv')
df['month'] = pd.to_datetime(df['month'])
df['training_completion_date'] = pd.to_datetime(df['training_completion_date'])

# Filter only matched records for accurate calculation
df_matched = df[df['match_status'] == 'Matched'].copy()

results = []
for emp_id, group in df_matched.groupby('employee_id'):
    name = group['name_x'].iloc[0]
    comp_date = group['training_completion_date'].iloc[0]

    before_sales = group[group['month'] < comp_date]['sales_amount']
    after_sales = group[group['month'] >= comp_date]['sales_amount']

    avg_before = before_sales.mean() if not before_sales.empty else 0.0
    avg_after = after_sales.mean() if not after_sales.empty else 0.0

    if avg_before > 0:
        pct_change = round(((avg_after - avg_before) / avg_before) * 100, 2)
    else:
        pct_change = 0.0

    results.append({
        'employee_id': emp_id,
        'name_x': name,
        'training_completion_date': comp_date.strftime('%Y-%m-%d'),
        'avg_sales_before': round(avg_before, 2),
        'avg_sales_after': round(avg_after, 2),
        'pct_change': pct_change
    })

report_df = pd.DataFrame(results)
report_df.to_csv('sales_training_impact_report.csv', index=False)

print("Calculation of Sales Impact has done Successfully.")