import pandas as pd
import base64

# Load data
cleaned_sales = pd.read_csv("cleaned_sales.csv")
audited_orders = pd.read_csv("audited_high_value_orders.csv")

# Summary numbers
total_revenue = cleaned_sales['order_revenue'].sum()
total_orders = len(cleaned_sales)
top_10_orders = cleaned_sales.nlargest(10, 'order_revenue')[['order_id', 'region', 'order_revenue']]

# Function to convert images to base64 for embedding directly in HTML (fixes image display issues)
def img_to_base64(img_path):
    with open(img_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')

region_plot_b64 = img_to_base64("region_sales_plot.png")
monthly_plot_b64 = img_to_base64("monthly_trend_plot.png")

# Generate HTML tables with custom classes for styling
top_10_html = top_10_orders.to_html(index=False, classes='data-table', border=0)

if not audited_orders.empty:
    audited_summary_html = audited_orders.to_html(index=False, classes='data-table', border=0)
    audited_revenue = audited_orders['order_revenue'].sum()
else:
    audited_summary_html = "<p>No audited high-value orders found.</p>"
    audited_revenue = 0.0

# HTML Template with modern CSS styling to make the report look professional
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Harborline Logistics Analysis Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f4f7f6;
            color: #333;
            margin: 0;
            padding: 20px;
            line-height: 1.6;
        }}
        .container {{
            max-width: 1000px;
            margin: auto;
            background: #fff;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-top: 0;
        }}
        h2 {{
            color: #2980b9;
            margin-top: 30px;
            border-left: 5px solid #3498db;
            padding-left: 10px;
        }}
        .summary-box {{
            display: flex;
            gap: 20px;
            margin-bottom: 30px;
        }}
        .summary-card {{
            flex: 1;
            background: #ecf0f1;
            padding: 20px;
            border-radius: 8px;
            text-align: center;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }}
        .summary-card h3 {{
            margin: 0 0 10px 0;
            color: #7f8c8d;
            font-size: 1.1em;
        }}
        .summary-card p {{
            margin: 0;
            font-size: 1.8em;
            font-weight: bold;
            color: #2c3e50;
        }}
        .chart-container {{
            text-align: center;
            margin: 20px 0;
        }}
        .chart-container img {{
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            border-radius: 4px;
            padding: 5px;
            background: #fff;
        }}
        .data-table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
            font-size: 0.95em;
        }}
        .data-table th, .data-table td {{
            padding: 12px 15px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        .data-table th {{
            background-color: #3498db;
            color: #ffffff;
            font-weight: bold;
        }}
        .data-table tr:nth-child(even) {{
            background-color: #f8f9fa;
        }}
        .data-table tr:hover {{
            background-color: #f1f1f1;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            color: #7f8c8d;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Harborline Logistics Analysis Report</h1>

        <h2>Executive Summary</h2>
        <div class="summary-box">
            <div class="summary-card">
                <h3>Total Revenue</h3>
                <p>${total_revenue:,.2f}</p>
            </div>
            <div class="summary-card">
                <h3>Total Orders</h3>
                <p>{total_orders}</p>
            </div>
            <div class="summary-card">
                <h3>High-Value Audited Orders</h3>
                <p>{len(audited_orders)}</p>
            </div>
        </div>

        <h2>Sales Performance Charts</h2>
        <div class="chart-container">
            <h3>Revenue by Region</h3>
            <img src="data:image/png;base64,{region_plot_b64}" alt="Region Sales Plot">
        </div>
        <div class="chart-container">
            <h3>Monthly Sales Trend</h3>
            <img src="data:image/png;base64,{monthly_plot_b64}" alt="Monthly Trend Plot">
        </div>

        <h2>Top 10 Orders by Revenue</h2>
        {top_10_html}

        <h2>Audited High-Value Orders</h2>
        <p><strong>Total High-Value Revenue:</strong> ${audited_revenue:,.2f}</p>
        {audited_summary_html}

        <div class="footer">
            <p>Harborline Logistics Data Analysis</p>
        </div>
    </div>
</body>
</html>
"""

with open("analysis_report.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("generate_report.py executed successfully.")