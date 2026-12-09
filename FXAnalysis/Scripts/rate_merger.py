import pandas as pd

def merge_rates():
    # Load datasets
    sales = pd.read_csv('Datasets/q3_sales_raw.csv')
    fx_rates = pd.read_csv('Datasets/fx_rates_reference.csv')

    # Merge on date and currency using left join to keep all transactions
    merged = sales.merge(fx_rates, on=['date', 'currency'], how='left')

    # Flag missing rates instead of dropping them
    merged['rate_status'] = merged['rate_to_usd'].apply(
        lambda x: 'Published' if pd.notnull(x) else 'Missing'
    )

    # Save intermediate merged file
    merged.to_csv('q3_sales_merged.csv', index=False)

    missing_count = (merged['rate_status'] == 'Missing').sum()
    print(f"Successfully merged {len(merged)} transactions.")
    print(f"Flagged {missing_count} transactions with missing rates.")

    return merged

if __name__ == "__main__":
    merge_rates()