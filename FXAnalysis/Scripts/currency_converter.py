import pandas as pd

def convert_currency():
    # Load the merged dataset
    df = pd.read_csv('q3_sales_merged.csv')

    # Print per-currency missing-rate counts
    missing_df = df[df['rate_status'] == 'Missing']
    missing_counts = missing_df['currency'].value_counts()

    print("--- Missing Rates Per Currency ---")
    if missing_counts.empty:
        print("No missing rates found.")
    else:
        print(missing_counts)
    print("----------------------------------")

    # Compute usd_amount rounded to two decimals
    df['usd_amount'] = df.apply(
        lambda row: round(row['local_amount'] * row['rate_to_usd'], 2)
        if pd.notnull(row['rate_to_usd']) else None,
        axis=1
    )

    # Export the final enriched dataset
    df.to_csv('q3_sales_enriched.csv', index=False)
    print("Exported enriched dataset to q3_sales_enriched.csv")

if __name__ == "__main__":
    convert_currency()