# Airbnb Dataset - Exploratory Data Analysis Report

## Overview
This project contains a comprehensive exploratory data analysis (EDA) of an Airbnb listings dataset. The analysis includes statistical summaries, data visualizations, correlation analysis, and an interactive dashboard for exploring the data.

## Dataset Information
- **Total Listings:** 6,000
- **Total Columns:** 16
- **File Size:** 1.02 MB
- **Source:** Airbnb dataset.xlsx

### Key Statistics
| Metric | Value |
|--------|-------|
| Average Price ($/night) | $138.73 |
| Average Rating | 4.80/5.0 |
| Average Accommodates | 2.82 guests |
| Price Range | $0 - $20,000 |
| Ratings Range | 0.0 - 5.0 |

## Dataset Columns
1. **Price** - Nightly rate in USD
2. **Room Type** - Type of accommodation (Entire home, Private room, Shared room, Hotel room)
3. **Rating** - Guest rating on a scale of 0-5
4. **Accommodates** - Number of guests the listing can accommodate
5. **# of Reviews** - Total number of guest reviews
6. **Availability** - Number of days available per year
7. **Host ID** - Unique identifier for the host
8. **Neighborhood ID** - Location identifier
9. Additional columns for various listing attributes

## Project Files

### 1. **EDA_Airbnb_Analysis.ipynb** (Jupyter Notebook)
Comprehensive exploratory data analysis with:
- Data loading and inspection
- Descriptive statistics (mean, median, std, quartiles)
- Missing value analysis
- Data distributions and histograms
- Correlation matrix and heatmap
- Outlier detection using IQR method
- Categorical analysis (Room Type, Neighborhood)
- Key insights and patterns
- 10+ interactive visualizations

**How to Use:**
```bash
jupyter notebook EDA_Airbnb_Analysis.ipynb
```

### 2. **Airbnb_Interactive_Dashboard.html** (Main Dashboard)
Interactive web-based dashboard with 10 fully functional Plotly visualizations:
- Key statistics cards (Total listings, Avg price, Avg rating, Avg accommodates)
- Price distribution by room type (Box plot)
- Room type distribution (Pie chart)
- Rating distribution (Histogram)
- Price vs accommodates (Scatter plot with log scale)
- Accommodates distribution (Histogram)
- Correlation heatmap (All numeric columns)
- Price distribution (<$500 listings)
- Rating vs number of reviews (Bubble chart)
- Availability distribution (Histogram)
- Host ID distribution (Histogram)

**How to Use:**
Simply open `Airbnb_Interactive_Dashboard.html` in any web browser. All charts are fully interactive with:
- Hover tooltips for detailed information
- Zoom and pan capabilities
- Legend toggling
- Download chart as PNG

### 3. **charts/** Directory
Contains 10 individual Plotly HTML chart files (chart1.html through chart10.html). Each file can be opened independently in a browser for detailed analysis of individual visualizations.

### 4. **create_plotly_visualizations.py** (Python Script)
Script that generates the interactive dashboard and all chart files. Uses Plotly library to create interactive visualizations.

**Dependencies:**
- pandas
- numpy
- plotly
- openpyxl

**How to Run:**
```bash
python create_plotly_visualizations.py
```

This will:
1. Create a `charts/` directory
2. Generate 10 individual Plotly HTML files
3. Create the main dashboard HTML file

## Key Findings

### Room Type Distribution
- Entire home: ~45% of listings
- Private room: ~48% of listings
- Shared room: ~5% of listings
- Hotel room: ~2% of listings

### Price Analysis
- Most listings are priced between $100-$200 per night
- Entire homes and hotel rooms command premium prices
- Private rooms are competitively priced
- Significant number of outliers (luxury properties >$1,000/night)

### Rating Insights
- Average rating is consistently high (4.80/5.0)
- Most listings have ratings between 4.5-5.0
- Listings with more reviews tend to have stable, high ratings
- Newer listings (few reviews) show more rating variability

### Accommodates Analysis
- Most listings accommodate 2-4 guests
- Price increases significantly with capacity
- Availability tends to decrease for larger properties

### Correlation Insights
- Strong positive correlation between Price and Accommodates
- Number of Reviews shows weak correlation with Price and Rating
- Availability not strongly correlated with Price or Rating

## Setup & Requirements

### Python Environment
To run the analysis scripts, ensure you have the following installed:

```bash
pip install pandas numpy matplotlib seaborn scipy plotly openpyxl jupyter
```

### Virtual Environment (Recommended)
```bash
python -m venv .venv
.venv\Scripts\activate  # For Windows
source .venv/bin/activate  # For macOS/Linux
pip install -r requirements.txt  # If a requirements.txt exists
```

## How to Explore the Data

### Option 1: Interactive Dashboard (Quickest)
1. Open `Airbnb_Interactive_Dashboard.html` in your web browser
2. Explore all visualizations with interactive features
3. No Python installation required

### Option 2: Jupyter Notebook (Most Detailed)
1. Install Jupyter: `pip install jupyter`
2. Run: `jupyter notebook EDA_Airbnb_Analysis.ipynb`
3. Execute cells to see analysis step-by-step
4. Modify and experiment with the data

### Option 3: Individual Charts
1. Open any chart file from the `charts/` directory in your browser
2. Interact with individual visualizations
3. Zoom, pan, and hover for details

## Data Quality Notes

### Missing Values
- Dataset contains some sparse columns (99%+ missing)
- Core analysis columns have minimal missing data
- Price, Rating, and Room Type are complete

### Outliers
- Identified luxury listings with extreme prices (>$5,000/night)
- Some listings with unusual rating distributions
- Host IDs show right-skewed distribution

### Data Completeness
- 6,000 listings analyzed
- 16 columns of information
- Sufficient data for statistical analysis

## Visualization Techniques Used

- **Box Plots** - Show price distribution by category with outliers
- **Pie Charts** - Display categorical proportions
- **Histograms** - Reveal distribution shapes and patterns
- **Scatter Plots** - Analyze relationships between variables
- **Heatmaps** - Show correlation strengths between variables
- **Bubble Charts** - Compare three variables simultaneously

## Technical Stack

- **Data Processing:** Python 3.13, Pandas, NumPy
- **Statistical Analysis:** SciPy
- **Visualization:** Plotly, Matplotlib, Seaborn
- **Data Format:** Excel (.xlsx)
- **Environment:** Jupyter Notebook
- **Web Display:** HTML5, CSS3, JavaScript (Plotly.js)

## Browser Compatibility

The interactive dashboard works best in:
- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge

JavaScript must be enabled for interactive features.

## Future Analysis Suggestions

1. Time-series analysis if review dates are available
2. Geographical heat maps using actual coordinates
3. Text analysis of review content
4. Predictive modeling for price estimation
5. Host performance metrics and clustering

## Author & Date
- **Analysis Date:** March 2026
- **Dataset:** Airbnb Listings

## Notes

- All analysis is current as of the dataset snapshot date
- Charts are responsive and optimized for desktop viewing
- The dashboard uses embedded HTML/CSS/JavaScript with no external CDN dependencies
- Each chart file is self-contained and can function independently

## Contact & Support

For questions about this analysis or to request additional visualizations:
1. Review the Jupyter notebook for detailed methodology
2. Check the chart files for specific visualization details
3. Refer to the key findings section for summary insights

---

**Last Updated:** March 17, 2026
