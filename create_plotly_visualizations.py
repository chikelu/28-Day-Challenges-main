import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import os

# Load the dataset
file_path = r"Airbnb dataset.xlsx"
df = pd.read_excel(file_path)

print("Generating charts...")

# Create output directory for chart HTMLs
chart_dir = "charts"
if not os.path.exists(chart_dir):
    os.makedirs(chart_dir)

# 1. Price by Room Type
fig1 = px.box(df, x='Room Type', y='Price', title='Price Distribution by Room Type', color='Room Type', points=False)
fig1.write_html(f"{chart_dir}/chart1.html")

# 2. Room Type Distribution
room_type_counts = df['Room Type'].value_counts()
fig2 = px.pie(values=room_type_counts.values, names=room_type_counts.index, title='Room Type Distribution')
fig2.write_html(f"{chart_dir}/chart2.html")

# 3. Rating Distribution
fig3 = px.histogram(df, x='Rating', nbins=25, title='Rating Distribution', color_discrete_sequence=['#FF6B6B'])
fig3.update_layout(showlegend=False)
fig3.write_html(f"{chart_dir}/chart3.html")

# 4. Price vs Accommodates
fig4 = px.scatter(df, x='Accommodates', y='Price', color='Room Type', title='Price vs Number of Accommodates', hover_data=['Rating', '# of Reviews'])
fig4.update_yaxes(type='log')
fig4.write_html(f"{chart_dir}/chart4.html")

# 5. Accommodates Distribution
fig5 = px.histogram(df, x='Accommodates', nbins=22, title='Accommodates Distribution', color_discrete_sequence=['#4ECDC4'])
fig5.update_layout(showlegend=False)
fig5.write_html(f"{chart_dir}/chart5.html")

# 6. Correlation Heatmap
numerical_data = df.select_dtypes(include=[np.number]).dropna(how='all', axis=1)
corr_matrix = numerical_data.corr()
fig6 = go.Figure(data=go.Heatmap(z=corr_matrix.values, x=corr_matrix.columns, y=corr_matrix.columns, colorscale='RdBu', zmid=0, text=np.round(corr_matrix.values, 2), texttemplate='%{text:.2f}'))
fig6.update_layout(title='Correlation Heatmap', height=600)
fig6.write_html(f"{chart_dir}/chart6.html")

# 7. Price Distribution < $500
fig7 = px.histogram(df[df['Price'] < 500], x='Price', nbins=50, title='Price Distribution (< $500)', color_discrete_sequence=['#95E1D3'])
fig7.update_layout(showlegend=False)
fig7.write_html(f"{chart_dir}/chart7.html")

# 8. Rating vs Reviews
fig8 = px.scatter(df, x='# of Reviews', y='Rating', size='Price', color='Room Type', title='Rating vs Number of Reviews (bubble size = price)', hover_data=['Price'])
fig8.write_html(f"{chart_dir}/chart8.html")

# 9. Availability Distribution
fig9 = px.histogram(df, x='Availability', nbins=40, title='Availability Distribution', color_discrete_sequence=['#F38181'])
fig9.update_layout(showlegend=False)
fig9.write_html(f"{chart_dir}/chart9.html")

# 10. Host ID Distribution
fig10 = px.histogram(df, x='Host ID', nbins=50, title='Host ID Distribution', color_discrete_sequence=['#AA96DA'])
fig10.update_layout(showlegend=False)
fig10.write_html(f"{chart_dir}/chart10.html")

print("Creating main dashboard...")

# Create the main dashboard HTML with iframes
html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Airbnb Dataset - Interactive Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 30px 20px;
            min-height: 100vh;
        }}
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }}
        h1 {{
            color: #1f4788;
            text-align: center;
            border-bottom: 4px solid #FF6B6B;
            padding-bottom: 20px;
            margin-bottom: 30px;
            font-size: 2.5em;
        }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin: 30px 0 40px 0;
        }}
        .stat-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
            transition: transform 0.3s;
        }}
        .stat-card:hover {{
            transform: translateY(-5px);
        }}
        .stat-value {{
            font-size: 28px;
            font-weight: bold;
            margin: 10px 0;
        }}
        .stat-label {{
            font-size: 14px;
            opacity: 0.9;
        }}
        h2 {{
            color: #FF6B6B;
            margin-top: 40px;
            margin-bottom: 15px;
            border-left: 6px solid #FF6B6B;
            padding-left: 15px;
            font-size: 1.5em;
        }}
        .chart-wrapper {{
            margin: 30px 0;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            padding: 15px;
            background-color: #fafafa;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
            overflow: hidden;
        }}
        .chart-wrapper iframe {{
            width: 100%;
            height: 600px;
            border: none;
            border-radius: 4px;
        }}
        footer {{
            text-align: center;
            margin-top: 50px;
            padding-top: 20px;
            border-top: 2px solid #e0e0e0;
            color: #666;
            font-size: 13px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Airbnb Dataset - Interactive EDA Dashboard</h1>
        
        <h2>Key Statistics</h2>
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">Total Listings</div>
                <div class="stat-value">{len(df):,}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Avg Price ($/night)</div>
                <div class="stat-value">${df['Price'].mean():.2f}</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Avg Rating</div>
                <div class="stat-value">{df['Rating'].mean():.2f}/5.0</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">Avg Accommodates</div>
                <div class="stat-value">{df['Accommodates'].mean():.1f} guests</div>
            </div>
        </div>

        <h2>Price Distribution by Room Type</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart1.html"></iframe>
        </div>

        <h2>Room Type Distribution</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart2.html"></iframe>
        </div>

        <h2>Rating Distribution</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart3.html"></iframe>
        </div>

        <h2>Price vs Accommodates</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart4.html"></iframe>
        </div>

        <h2>Accommodates Distribution</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart5.html"></iframe>
        </div>

        <h2>Correlation Heatmap</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart6.html"></iframe>
        </div>

        <h2>Price Distribution (< $500)</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart7.html"></iframe>
        </div>

        <h2>Rating vs Number of Reviews</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart8.html"></iframe>
        </div>

        <h2>Availability Distribution</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart9.html"></iframe>
        </div>

        <h2>Host ID Distribution</h2>
        <div class="chart-wrapper">
            <iframe src="charts/chart10.html"></iframe>
        </div>

        <footer>
            Generated: {pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")} | Airbnb Dataset Analysis | All charts are fully interactive and responsive
        </footer>
    </div>
</body>
</html>
"""

with open('Airbnb_Interactive_Dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Success! Interactive dashboard created")
print(f"Main file: Airbnb_Interactive_Dashboard.html")
print(f"Chart files: charts/ directory (10 interactive Plotly charts)")
print(f"All charts are now fully functional with hover, zoom, and pan features")
