# Dataset Setup Guide

This guide explains how to obtain and use the traffic accidents dataset with this dashboard.

## 🚨 Important Note

The `traffic_accidents.csv` file is **not included** in this repository because it exceeds GitHub's 25MB file size limit (31+ MB). You have several options to use the dataset with this dashboard.

---

## Option 1: Download the Dataset (Recommended)

### From Google Drive

**📥 [Download Traffic Accidents CSV Here](https://drive.google.com/file/d/1FcWlYuTqFyUW3wYs3gpqp-shPIrOwoaH/view?usp=drive_link)**

After downloading:
1. Place the file in the project root directory
2. Rename it to `traffic_accidents.csv`
3. Run the dashboard: `streamlit run traffic_dashboard.py`

---

## Option 2: Use the File Uploader

The dashboard has a built-in file uploader:

1. Run the dashboard without the CSV file:
   ```bash
   streamlit run traffic_dashboard.py
   ```

2. In the sidebar, click **"Upload traffic_accidents.csv"**

3. Select your CSV file from your computer

4. The dashboard will load and analyze your data

**Advantages:**
- No need to store large files in the repository
- Works with any traffic accident dataset
- Easy to switch between different datasets

---

## Option 3: Use Git LFS (For GitHub Users)

If you want to store the large CSV file in your repository:

### Install Git LFS

**Windows:**
Download from [git-lfs.github.com](https://git-lfs.github.com/)

**macOS:**
```bash
brew install git-lfs
```

**Linux:**
```bash
sudo apt-get install git-lfs
```

### Setup Git LFS

```bash
# Initialize Git LFS in your repository
git lfs install

# Track your large CSV file (already configured in .gitattributes)
git lfs track "traffic_accidents.csv"

# Add and commit
git add .gitattributes
git add traffic_accidents.csv
git commit -m "Add large dataset with Git LFS"

# Push to GitHub
git push origin main
```

**Note:** Git LFS has storage limits on free GitHub accounts (1GB storage, 1GB bandwidth per month)

---

## Option 4: Create a Sample Dataset

If you don't have access to the full dataset, create a sample:

```python
import pandas as pd

# Load your full dataset
df = pd.read_csv('path/to/full/traffic_accidents.csv')

# Create a sample with first 10,000 rows
sample_df = df.head(10000)

# Save the sample
sample_df.to_csv('traffic_accidents_sample.csv', index=False)
```

Then rename `traffic_accidents_sample.csv` to `traffic_accidents.csv` and use it with the dashboard.

---

## Option 5: Host on External Services

### Google Drive
1. Upload CSV to Google Drive
2. Right-click → Get link → Set to "Anyone with link can view"
3. Update README with the download link

### Kaggle Datasets
1. Create account on [kaggle.com](https://www.kaggle.com)
2. Create new dataset
3. Upload your CSV
4. Make it public
5. Link to dataset in README

### AWS S3 (Advanced)
1. Create S3 bucket
2. Upload CSV file
3. Set public read permissions
4. Use S3 URL in README

### Data.world
1. Create account on [data.world](https://data.world)
2. Create new dataset
3. Upload CSV
4. Share public link

---

## Dataset Requirements

Your CSV file should contain these columns (column names are flexible):

### Required Columns:
- `crash_date` or `date` - Date/time of accident
- `day_of_week` or `dayofweek` - Day name
- `hour` - Hour of day (0-23)

### Recommended Columns:
- `injuries_total` or `total_injuries` - Number of injuries
- `fatalities_total` or `total_fatalities` - Number of deaths
- `roadway_surface_cond` or `road_surface` - Road condition
- `lighting_condition` or `lighting` - Light conditions
- `crash_type` or `type` - Type of collision
- `num_units` or `units` - Vehicles involved
- `primary_contributory_cause` or `cause` - Main cause
- `intersection_related` or `intersection` - At intersection? (Yes/No)
- `weather` - Weather conditions
- `latitude`, `longitude` - GPS coordinates

**Note**: The dashboard automatically handles various column name formats (uppercase, lowercase, with/without underscores).

---

## Verify Your Dataset

After setting up your dataset, run this check:

```python
import pandas as pd

# Load your CSV
df = pd.read_csv('traffic_accidents.csv')

# Check basic info
print("Dataset shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst few rows:")
print(df.head())
print("\nData types:")
print(df.dtypes)
```

---

## Troubleshooting

### Issue: "File not found"
**Solution**: Ensure the CSV is in the same directory as `traffic_dashboard.py` and named exactly `traffic_accidents.csv`

### Issue: "Column not found" errors
**Solution**: Check column names in your CSV. The dashboard is flexible, but if issues persist, rename columns to match the expected names.

### Issue: "Memory Error" with large files
**Solution**: 
- Use a sample dataset (first 100k rows)
- Increase Python memory limit
- Use a machine with more RAM
- Filter the dataset before loading

### Issue: Git LFS bandwidth exceeded
**Solution**: Use external hosting (Google Drive, Kaggle) instead

---

## Dataset Sources

Common sources for traffic accident data:

- **City Open Data Portals**: Chicago, NYC, LA, etc.
- **NHTSA**: National Highway Traffic Safety Administration
- **State DOT**: State Department of Transportation websites
- **Kaggle**: Search for "traffic accidents" datasets
- **Data.gov**: Federal government open data

---

## Questions?

If you have issues with dataset setup:
1. Check the troubleshooting section above
2. Open an issue on GitHub
3. Ensure your CSV matches the expected format

---

**Once your dataset is ready, run:**
```bash
streamlit run traffic_dashboard.py
```

Happy analyzing! 📊🚗
