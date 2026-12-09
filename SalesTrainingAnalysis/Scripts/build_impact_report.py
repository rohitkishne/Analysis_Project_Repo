import pandas as pd
import matplotlib.pyplot as plt
import io
import base64

# Load the impact report data
df = pd.read_csv('sales_training_impact_report.csv')

# Generate bar chart
fig, ax = plt.subplots(figsize=(10, 6))
colors = ['#27ae60' if x > 0 else '#c0392b' for x in df['pct_change']]
ax.bar(df['name_x'], df['pct_change'], color=colors)
ax.set_xlabel('Sales Representative', fontsize=12)
ax.set_ylabel('Percentage Change (%)', fontsize=12)
ax.set_title('Sales Impact After Advanced Sales Techniques Training', fontsize=14, fontweight='bold')
ax.tick_params(axis='x', rotation=45)
ax.grid(axis='y', linestyle='--', alpha=0.6)
plt.tight_layout()

# Save chart to a file as required by the task
plt.savefig('sales_impact_chart.png')

# Convert chart to base64 for HTML embedding (Fixes visibility issue in local HTML)
buf = io.BytesIO()
plt.savefig(buf, format='png')
plt.close(fig)
buf.seek(0)
img_base64 = base64.b64encode(buf.read()).decode('utf-8')

# Calculate summary statistics
avg_pct_change = df['pct_change'].mean()
total_reps = len(df)
positive_impact = len(df[df['pct_change'] > 0])

# Professional HTML Template
html_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Training Impact Summary Report</title>
    <style>
        :root {
            --primary-color: #2c3e50;
            --accent-color: #3498db;
            --success-color: #27ae60;
            --danger-color: #c0392b;
            --bg-color: #f4f7f6;
            --card-bg: #ffffff;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: var(--bg-color);
            color: #333;
            margin: 0;
            padding: 20px;
            line-height: 1.6;
        }
        .container {
            max-width: 1100px;
            margin: 0 auto;
            background: var(--card-bg);
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        header {
            border-bottom: 2px solid var(--accent-color);
            margin-bottom: 25px;
            padding-bottom: 15px;
        }
        h1 { color: var(--primary-color); margin: 0; font-size: 24px; }
        .subtitle { color: #7f8c8d; font-size: 14px; margin-top: 5px; }
        .summary-cards { display: flex; gap: 20px; margin-bottom: 30px; }
        .card {
            flex: 1; background: #f8f9fa; padding: 20px;
            border-radius: 6px; border-left: 5px solid var(--accent-color);
        }
        .card h3 { margin: 0 0 10px 0; font-size: 14px; color: #7f8c8d; text-transform: uppercase; }
        .card p { margin: 0; font-size: 24px; font-weight: bold; color: var(--primary-color); }
        .card.success { border-left-color: var(--success-color); }
        .chart-container {
            text-align: center; margin: 30px 0; background: #fcfcfc;
            padding: 20px; border-radius: 6px; border: 1px solid #e0e0e0;
        }
        .chart-container img { max-width: 100%; height: auto; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; font-size: 14px; }
        th { background-color: var(--primary-color); color: white; padding: 12px; text-align: left; font-weight: 600; }
        td { padding: 10px 12px; border-bottom: 1px solid #e0e0e0; }
        tr:nth-child(even) { background-color: #f9f9f9; }
        tr:hover { background-color: #f1f5f8; }
        .positive { color: var(--success-color); font-weight: bold; }
        .negative { color: var(--danger-color); font-weight: bold; }
        footer { margin-top: 30px; text-align: center; font-size: 12px; color: #95a5a6; border-top: 1px solid #e0e0e0; padding-top: 15px; }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Advanced Sales Techniques Training</h1>
            <div class="subtitle">Impact Analysis & Performance Summary Report</div>
        </header>

        <div class="summary-cards">
            <div class="card">
                <h3>Total Representatives</h3>
                <p>TOTAL_REPS_PLACEHOLDER</p>
            </div>
            <div class="card success">
                <h3>Average Sales Increase</h3>
                <p>AVG_PCT_PLACEHOLDER%</p>
            </div>
            <div class="card">
                <h3>Positive Impact</h3>
                <p>POSITIVE_IMPACT_PLACEHOLDER / TOTAL_REPS_PLACEHOLDER</p>
            </div>
        </div>

        <div class="chart-container">
            <h2 style="color: var(--primary-color); margin-top:0;">Performance Distribution</h2>
            <img src="data:image/png;base64,IMG_BASE64_PLACEHOLDER" alt="Sales Impact Bar Chart">
        </div>

        <h2 style="color: var(--primary-color);">Detailed Performance Metrics</h2>
        <table>
            <thead>
                <tr>
                    <th>Employee ID</th>
                    <th>Name</th>
                    <th>Training Date</th>
                    <th>Avg Sales Before</th>
                    <th>Avg Sales After</th>
                    <th>% Change</th>
                </tr>
            </thead>
            <tbody>
                TABLE_ROWS_PLACEHOLDER
            </tbody>
        </table>
        <footer>
            Advanced Sales Techniques Training.
        </footer>
    </div>
</body>
</html>"""

# Build table rows dynamically
table_rows = ""
for _, row in df.iterrows():
    pct_class = 'positive' if row['pct_change'] > 0 else 'negative' if row['pct_change'] < 0 else ''
    table_rows += f"""
                <tr>
                    <td>{row['employee_id']}</td>
                    <td>{row['name_x']}</td>
                    <td>{row['training_completion_date']}</td>
                    <td>${row['avg_sales_before']:,.2f}</td>
                    <td>${row['avg_sales_after']:,.2f}</td>
                    <td class="{pct_class}">{row['pct_change']:.2f}%</td>
                </tr>"""

# Replace placeholders in HTML template
html_content = html_template.replace("TOTAL_REPS_PLACEHOLDER", str(total_reps))
html_content = html_content.replace("AVG_PCT_PLACEHOLDER", f"{avg_pct_change:.2f}")
html_content = html_content.replace("POSITIVE_IMPACT_PLACEHOLDER", str(positive_impact))
html_content = html_content.replace("IMG_BASE64_PLACEHOLDER", img_base64)
html_content = html_content.replace("TABLE_ROWS_PLACEHOLDER", table_rows)

# Write the final professional HTML report
with open('training_impact_summary.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Build Impact Report has been Successfully Created.")