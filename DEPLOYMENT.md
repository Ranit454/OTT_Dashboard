# Deployment Guide - OTT Analytics Dashboard

This guide will help you deploy your Streamlit dashboard to **Streamlit Cloud** (free hosting).

## Option 1: Streamlit Cloud (Recommended - FREE)

Streamlit Cloud is the easiest way to host your dashboard for free.

### Prerequisites
1. A GitHub account (free)
2. Your code pushed to a GitHub repository

### Steps

#### 1. Create a GitHub Repository

1. Go to [GitHub](https://github.com) and sign in
2. Click the "+" icon in the top right → "New repository"
3. Name it (e.g., `ott-analytics-dashboard`)
4. Make it **Public** (required for free Streamlit Cloud)
5. Click "Create repository"

#### 2. Push Your Code to GitHub

Open PowerShell/Command Prompt in your project folder and run:

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - OTT Analytics Dashboard"

# Add your GitHub repository as remote (replace YOUR_USERNAME and REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

#### 3. Deploy to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository
5. Set:
   - **Main file path**: `src/app.py`
   - **App URL**: Choose a custom name (e.g., `ott-analytics-dashboard`)
6. Click "Deploy"

#### 4. Important: Update File Paths for Cloud

The app needs to find data files. Update `src/app.py` line ~40:

**Change from:**
```python
data_path = "data" if os.path.exists("data") else "../data"
```

**To:**
```python
# For Streamlit Cloud, data should be in the root directory
data_path = "data"
```

Also ensure your `data/` folder is committed to GitHub (not in .gitignore).

### Your Dashboard Will Be Live!

Once deployed, you'll get a URL like:
`https://YOUR_APP_NAME.streamlit.app`

Share this URL with anyone to view your dashboard!

---

## Option 2: Local Testing First

Before deploying, test locally:

```bash
# Activate virtual environment
.\venv\Scripts\Activate.ps1  # Windows PowerShell
# OR
venv\Scripts\activate.bat     # Windows CMD

# Run the app
streamlit run src/app.py
```

The app will open at `http://localhost:8501`

---

## Option 3: Other Hosting Options

### Heroku
- Requires Procfile and additional setup
- Free tier discontinued, paid plans available

### AWS/GCP/Azure
- More complex setup
- Requires cloud account and configuration

### Railway/Render
- Similar to Heroku
- Free tiers available with limitations

---

## Troubleshooting

### Issue: "Module not found" error
**Solution**: Ensure all imports in `src/app.py` use relative imports or adjust paths.

### Issue: "File not found" for CSV files
**Solution**: 
1. Make sure `data/` folder is in the repository root
2. Check that CSV files are committed to Git
3. Update the `data_path` in `src/app.py` if needed

### Issue: App loads but shows "No data"
**Solution**: 
1. Check that CSV files are in the `data/` directory
2. Verify file names match: `airtel-report.csv`, `wynk-report.csv`, `jiosaavn-report.csv`
3. Check the console for error messages

---

## Quick Deploy Checklist

- [ ] Code is pushed to GitHub
- [ ] `data/` folder is in the repository
- [ ] `requirements.txt` is in the root
- [ ] `src/app.py` has correct data path
- [ ] All dependencies are in `requirements.txt`
- [ ] Repository is public (for free Streamlit Cloud)

---

## Need Help?

- Streamlit Cloud Docs: https://docs.streamlit.io/streamlit-community-cloud
- Streamlit Forum: https://discuss.streamlit.io

