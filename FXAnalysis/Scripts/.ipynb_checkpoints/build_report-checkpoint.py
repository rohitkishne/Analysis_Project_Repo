import pandas as pd
import os
import base64

def build_html_report():
    # Load summary
    summary = pd.read_csv('regional_summary.csv')
    
    # Check if spot_checks.csv exists or not
    spot_checks_path = 'spot_checks.csv'
    if os.path.exists(spot_checks_path):
        spot_checks = pd.read_csv(spot_checks_path)
        spot_checks_html = spot_checks.to_html(index=False, classes='spot-checks')
    else:
        spot_checks_html = "<p><em>spot_checks.csv not found. Please complete the Excel reconciliation first.</em></p>"
    
    # Convert summary dataframe to HTML table
    summary_html = summary.to_html(index=False, classes='summary-table')
    
    # Read the chart image and encode it in base64 to embed it directly in the HTML.
    # This ensures the chart is always rendered and truly "embedded", regardless of folder moves.
    chart_path = 'region_sales_chart.png'
    if os.path.exists(chart_path):
        with open(chart_path, 'rb') as f:
            img_data = base64.b64encode(f.read()).decode('utf-8')
        img_src = f"data:image/png;base64,{img_data}"
    else:
        img_src = ""
    
    # Build HTML template using the exact phrasing from the subtask
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Q3 2024 Sales Summary</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; color: #333; }}
        h1 {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
        h2 {{ color: #2980b9; margin-top: 30px; }}
        table {{ border-collapse: collapse; width: 100%; margin-bottom: 20px; }}
        th, td {{ border: 1px solid #ddd; padding: 10px; text-align: left; }}
        th {{ background-color: #f2f2f2; color: #2c3e50; }}
        .chart-container {{ text-align: center; margin: 20px 0; }}
        .chart-container img {{ max-width: 100%; border: 1px solid #ccc; padding: 5px; }}
    </style>
</head>
<body>
    <h1>Q3 2024 Regional Sales Summary</h1>
    
    <h2>Regional Summary Table</h2>
    {summary_html}
    
    <h2>Regional Sales Chart</h2>
    <div class="chart-container">
        <img src="{img_src}" alt="Q3 2024 Regional Sales (USD)">
    </div>
    
    <h2>Five-Region Verification Section</h2>
    <p>This section is grounded in the spot_checks.csv check.</p>
    {spot_checks_html}
    
</body>
</html>
"""
    
    # Save HTML report
    report_path = 'q3_sales_summary.html'
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
        
    print(f"Report successfully generated as {report_path}")

if __name__ == "__main__":
    build_html_report()