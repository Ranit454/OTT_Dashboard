# OTT Analytics Dashboard

A comprehensive analytics dashboard for analyzing streaming data from multiple music/OTT platforms (Airtel, Wynk, JioSaavn).

## Project Structure

```
ottdashboard/
├── data/                    # Raw CSV data files
│   ├── airtel-report.csv
│   ├── wynk-report.csv
│   └── jiosaavn-report.csv
├── src/                     # Source code
│   ├── data_loading.py     # Functions to load CSV files
│   ├── data_cleaning.py    # Data cleaning and merging logic
│   ├── metrics.py          # Metric calculation functions
│   ├── plots.py            # Visualization functions
│   └── app.py              # Main Streamlit dashboard
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Features

- **Multi-platform Analysis**: Aggregate data from Airtel, Wynk, and JioSaavn
- **Revenue Analytics**: Month-wise trends, platform comparisons, country-wise breakdowns
- **Content Insights**: Top artists, albums, and tracks by revenue
- **Streaming Analysis**: Distribution by stream type (download, cloud match, ad-supported, etc.)
- **Caller Tune Analytics**: Platform-wise caller tune performance
- **Interactive Visualizations**: Interactive charts using Plotly
- **Filtering & Exploration**: Date range, platform, and country filters

## Setup Instructions

### 1. Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Dashboard

```bash
streamlit run src/app.py
```

The dashboard will open in your default web browser at `http://localhost:8501`

## Usage

1. Launch the dashboard using the command above
2. Use the sidebar filters to:
   - Select date ranges
   - Filter by platform (Airtel, Wynk, JioSaavn)
   - Filter by country (if available)
3. Explore the various sections:
   - **KPIs**: High-level metrics at a glance
   - **Revenue Trends**: Month-wise revenue visualization
   - **Platform Comparison**: Revenue breakdown by platform
   - **Streaming Types**: Distribution of different stream types
   - **Caller Tunes**: Caller tune performance analysis
   - **Geographic Analysis**: Country-wise revenue trends
   - **Top Content**: Top artists, albums, and tracks

## Development Phases

This project was built in phases:
1. ✅ Project setup and structure
2. ✅ Data loading and exploration
3. ✅ Data cleaning and schema unification
4. ✅ Metrics calculation
5. ✅ Visualization functions
6. ✅ Streamlit dashboard
7. ✅ Final polish and documentation

## Quick Start (Local)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the dashboard:**
   ```bash
   streamlit run src/app.py
   ```

3. **Open your browser:**
   The app will automatically open at `http://localhost:8501`

## Deploy to Live Hosting (Streamlit Cloud - FREE)

### Step 1: Prepare for Deployment
```bash
# Run the deployment helper
python deploy.py
```

### Step 2: Push to GitHub
```bash
# Initialize Git (if not done)
git init

# Add all files
git add .

# Commit
git commit -m "OTT Analytics Dashboard - Ready for deployment"

# Create a repository on GitHub, then:
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git branch -M main
git push -u origin main
```

### Step 3: Deploy to Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click "New app"
4. Select your repository
5. Set **Main file path**: `src/app.py`
6. Click "Deploy"

**Your dashboard will be live in minutes!** 🚀

For detailed deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md)

## Notes

- Ensure all CSV files are placed in the `data/` directory
- The dashboard handles missing data gracefully (e.g., if stream_type or country columns don't exist)
- All visualizations are interactive and can be exported

## Author

Intern at Music/OTT Company

