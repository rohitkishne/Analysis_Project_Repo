import pandas as pd
import matplotlib.pyplot as plt

def generate_summary_and_chart():
    # Load enriched dataset
    df = pd.read_csv('q3_sales_enriched.csv')

    # Filter out rows with missing rates for the financial summary
    df_valid = df.dropna(subset=['usd_amount'])

    # Calculate regional USD sales totals, transaction counts, and averages
    summary = df_valid.groupby('region').agg(
        total_usd_sales=('usd_amount', 'sum'),
        transaction_count=('transaction_id', 'count'),
        average_order_value=('usd_amount', 'mean')
    ).reset_index()

    # Round numerical columns
    summary['total_usd_sales'] = summary['total_usd_sales'].round(2)
    summary['average_order_value'] = summary['average_order_value'].round(2)

    # Sort descending by total sales
    summary = summary.sort_values(by='total_usd_sales', ascending=False)

    # Save summary to CSV
    summary.to_csv('regional_summary.csv', index=False)

    # Render matplotlib bar chart at exactly 800x600 pixels (8x6 inches at 100 dpi)
    plt.figure(figsize=(8, 6), dpi=100)
    plt.bar(summary['region'], summary['total_usd_sales'], color='#4C72B0', edgecolor='black')

    plt.title('Q3 2024 Regional Sales (USD)', fontsize=14, fontweight='bold')
    plt.xlabel('Region', fontsize=12, fontweight='bold')
    plt.ylabel('Total Sales (USD)', fontsize=12, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

    # Save chart
    plt.savefig('region_sales_chart.png', dpi=100)
    print("Chart saved as region_sales_chart.png (800x600)")
    plt.close()

if __name__ == "__main__":
    generate_summary_and_chart()