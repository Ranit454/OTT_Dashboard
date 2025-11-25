# 🚀 Quick Start Guide - OTT Analytics Dashboard

## For Immediate Local Testing

### 1. Install Dependencies (One Time)
```powershell
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install packages
pip install -r requirements.txt
```

### 2. Run the Dashboard
```powershell
streamlit run src/app.py
```

**That's it!** Your dashboard will open automatically in your browser at `http://localhost:8501`

---

## For Live Hosting (Show to Others)

### Option A: Streamlit Cloud (Easiest - FREE)

**Time needed: 10-15 minutes**

1. **Create GitHub Account** (if you don't have one)
   - Go to https://github.com
   - Sign up (free)

2. **Push Code to GitHub**
   ```powershell
   # Run the helper script
   python deploy.py
   
   # Initialize Git (if not done)
   git init
   git add .
   git commit -m "OTT Analytics Dashboard"
   
   # Create repository on GitHub, then:
   git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

3. **Deploy to Streamlit Cloud**
   - Go to https://share.streamlit.io
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Main file: `src/app.py`
   - Click "Deploy"

4. **Share Your Live URL**
   - You'll get a URL like: `https://your-app-name.streamlit.app`
   - Share this with anyone!

---

## What the Dashboard Shows

✅ **Key Performance Indicators (KPIs)**
- Total Revenue
- Total Streams
- Unique Artists, Tracks, Albums
- Number of Platforms

✅ **Revenue Analytics**
- Month-wise revenue trends
- Platform comparison (Airtel vs Wynk vs JioSaavn)

✅ **Streaming Analysis**
- Stream type distribution (Ad-Supported, Subscription, Trial)
- Caller tune statistics

✅ **Geographic Analysis**
- Country-wise revenue breakdown

✅ **Top Content**
- Top 10 Artists by Revenue
- Top 10 Albums by Revenue
- Top 10 Tracks by Revenue

✅ **Interactive Features**
- Filter by platform
- Filter by date range (if available)
- Filter by country (if available)
- All charts are interactive (zoom, hover, export)

---

## Troubleshooting

### "Module not found" error
**Fix:** Make sure you activated the virtual environment and installed requirements:
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### "No data loaded" message
**Fix:** Check that CSV files are in the `data/` folder:
- `data/airtel-report.csv`
- `data/wynk-report.csv`
- `data/jiosaavn-report.csv`

### App won't start
**Fix:** Make sure Streamlit is installed:
```powershell
pip install streamlit
```

---

## Need Help?

- See `DEPLOYMENT.md` for detailed deployment instructions
- See `README.md` for full project documentation
- Check the code comments - everything is well-documented!

---

## Project Structure

```
ottdashboard/
├── data/              # Your CSV files go here
├── src/               # Source code
│   ├── app.py        # Main dashboard (run this!)
│   ├── data_loading.py
│   ├── data_cleaning.py
│   ├── metrics.py
│   └── plots.py
├── requirements.txt  # Dependencies
└── README.md         # Full documentation
```

---

**You're all set! 🎉**

