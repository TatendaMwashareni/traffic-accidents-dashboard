# Traffic Accidents Dashboard 🚗📊

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An interactive web-based dashboard built with Streamlit for analyzing traffic accident data. This dashboard provides comprehensive visualizations and insights into crash patterns, severity factors, contributing causes, and temporal trends.

## 🎯 Features

### 📊 Interactive Visualizations
- **KPI Metrics**: Total crashes, injuries, average severity, and intersection-related percentages
- **Temporal Analysis**: Crashes by day of week, hour, and month with heatmaps
- **Severity Analysis**: Injury patterns by roadway conditions and lighting
- **Cause Analysis**: Top contributory factors and crash type distributions
- **Geospatial Ready**: Latitude/longitude columns available for mapping extensions

### 🎛️ Dynamic Filtering
Filter data in real-time by:
- Year and Month
- Day of Week
- Weather Conditions
- Lighting Conditions
- Roadway Surface Conditions
- Intersection vs Non-Intersection

### 📈 Advanced Analytics
- Heatmaps showing peak crash times
- Correlation between units involved and injury severity
- Seasonal trend analysis
- Crash type distribution by lighting conditions
- Box plots for severity comparisons

## 🗂️ Dataset

The dashboard expects a CSV file named `traffic_accidents.csv` with the following columns:

| Column | Description |
|--------|-------------|
| `crash_date` | Date and time of the accident |
| `day_of_week` | Day when the crash occurred |
| `hour` | Hour of the day (0-23) |
| `month` | Month of the year |
| `injuries_total` | Total number of injuries |
| `fatalities_total` | Total number of fatalities |
| `roadway_surface_cond` | Road surface condition (dry, wet, icy, etc.) |
| `lighting_condition` | Lighting at time of crash |
| `crash_type` | Type of collision |
| `num_units` | Number of vehicles/units involved |
| `primary_contributory_cause` | Main cause of the accident |
| `intersection_related` | Whether crash occurred at intersection |
| `weather` | Weather conditions |
| `latitude` / `longitude` | Geographic coordinates |

**Note**: The dashboard is flexible and will work with variations in column naming (case-insensitive, with/without underscores).

## 📁 Dataset Download

**📥 Download the dataset here:** [Traffic Accidents CSV on Google Drive](https://drive.google.com/file/d/1FcWlYuTqFyUW3wYs3gpqp-shPIrOwoaH/view?usp=drive_link)

The dataset (31+ MB) is hosted on Google Drive since it exceeds GitHub's 25MB file size limit.

### How to Use the Dataset:

**Option 1: Download and Place Locally**
1. Click the Google Drive link above
2. Download `traffic_accidents.csv`
3. Place it in the project root directory (same folder as `traffic_dashboard.py`)
4. Run the dashboard: `streamlit run traffic_dashboard.py`

**Option 2: Use the Built-in File Uploader**
1. Run the dashboard without downloading: `streamlit run traffic_dashboard.py`
2. Use the sidebar file uploader to select your CSV
3. The dashboard will load your data

### Alternative: Git LFS (For Advanced Users)
```bash
# Install Git LFS
git lfs install

# Track your large CSV file
git lfs track "traffic_accidents.csv"

# Add the tracking file
git add .gitattributes

# Commit and push normally
git add traffic_accidents.csv
git commit -m "Add dataset with Git LFS"
git push
```

**Note:** Git LFS has storage limits on free GitHub accounts (1GB storage, 1GB bandwidth per month)

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/traffic-accidents-dashboard.git
cd traffic-accidents-dashboard
```

### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download the Dataset
**Important:** Download the CSV from Google Drive:
- [Traffic Accidents CSV](https://drive.google.com/file/d/1FcWlYuTqFyUW3wYs3gpqp-shPIrOwoaH/view?usp=drive_link)
- Save as `traffic_accidents.csv` in the project root directory

*Alternatively, you can use the file uploader in the dashboard sidebar.*

### 5. Run the Dashboard
```bash
streamlit run traffic_dashboard.py
```

The dashboard will open automatically in your default browser at `http://localhost:8501`

## 💻 Usage

### Running Locally
```bash
streamlit run traffic_dashboard.py
```

### Using Custom Dataset
If your CSV is not named `traffic_accidents.csv` or is in a different location:
1. Launch the dashboard
2. Use the sidebar file uploader
3. Select your CSV file

### Filters and Navigation
- **Sidebar**: Use filters to narrow down the data
- **Tabs**: Navigate between different analysis views:
  - Overview: KPIs and summary statistics
  - Timing: When crashes occur
  - Severity: Injury patterns and conditions
  - Contributors: Causes and locations
  - Answers: Quick insights summary

## 📊 Dashboard Sections

### 1. Overview Tab
- Total crashes, injuries, and key metrics
- Crashes by day of week (table)
- Crashes by month (table)

### 2. When Do Crashes Happen?
- Bar chart: Crashes by day of week
- Heatmap: Crashes by hour and day
- Line chart: Monthly trends over time

### 3. Severity and Conditions
- Box plot: Injuries by roadway surface
- Stacked bar: Crash types by lighting condition
- Scatter: Units involved vs. injuries (with trendline)

### 4. Contributors and Locations
- Horizontal bar: Top 10 contributory causes
- Pie chart: Intersection vs. non-intersection crashes

### 5. Answers Tab
Quick summary of key findings based on current filters

## 🛠️ Technologies Used

- **[Streamlit](https://streamlit.io/)** - Web application framework
- **[Pandas](https://pandas.pydata.org/)** - Data manipulation and analysis
- **[Plotly Express](https://plotly.com/python/plotly-express/)** - Interactive visualizations
- **[NumPy](https://numpy.org/)** - Numerical computing

## 📂 Project Structure

```
traffic-accidents-dashboard/
│
├── traffic_dashboard.py          # Main dashboard application
├── traffic_accidents.csv          # Dataset (not included - see setup)
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
├── .gitignore                     # Git ignore file
├── .gitattributes                 # Git LFS tracking (if using LFS)
├── LICENSE                        # MIT License
└── DATA_SETUP.md                  # Guide for obtaining/using the dataset
```

## 🎨 Customization

### Modify Visualizations
Edit the relevant tab sections in `traffic_dashboard.py`:
```python
with tabs[0]:  # Overview tab
    # Add your custom charts here
```

### Add New Filters
Extend the sidebar filter section:
```python
new_filter = pick("Filter Label", df["column_name"], "filter_key")
```

### Change Color Schemes
Modify Plotly chart colors:
```python
fig = px.bar(data, color_discrete_sequence=['#FF0000', '#00FF00'])
```

## 🔍 Sample Insights

Based on typical traffic accident data, the dashboard can reveal:

- **Peak Times**: Most crashes occur during rush hours (7-9 AM, 4-6 PM)
- **Dangerous Days**: Friday typically has the highest crash counts
- **Weather Impact**: Wet or icy conditions significantly increase severity
- **Lighting Effects**: Different crash types dominate in daylight vs. darkness
- **Intersection Safety**: High percentage of crashes occur at intersections
- **Common Causes**: Driver distraction, speeding, and failure to yield

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🚦 Deployment

### Deploy to Streamlit Cloud (Free)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Click "New app"
5. Select your repository
6. Set main file: `traffic_dashboard.py`
7. Click "Deploy"

**Note**: For large datasets, use external hosting or file uploader feature

---

**Made with ❤️ and Python**
