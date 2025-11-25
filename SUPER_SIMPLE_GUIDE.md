# 🎯 SUPER SIMPLE GUIDE - Just Copy and Paste!

## Step 1: Open PowerShell (Terminal)

1. Press `Windows Key` on your keyboard
2. Type `PowerShell`
3. Click on "Windows PowerShell"
4. A black window will open - that's where you'll type commands!

---

## Step 2: Go to Your Project Folder

Copy and paste this EXACT command (one line at a time):

```powershell
cd "C:\Users\RANIT NANDI\Desktop\ottdashboard"
```

Press Enter after pasting.

---

## Step 3: Create Virtual Environment (One Time Only)

Copy and paste these commands ONE BY ONE:

```powershell
python -m venv venv
```

Press Enter. Wait for it to finish.

Then:

```powershell
.\venv\Scripts\Activate.ps1
```

Press Enter. You should see `(venv)` appear at the start of the line.

---

## Step 4: Install Everything Needed

Copy and paste this:

```powershell
pip install -r requirements.txt
```

Press Enter. Wait for it to finish (this might take 2-3 minutes).

---

## Step 5: Run Your Dashboard!

Copy and paste this:

```powershell
streamlit run src/app.py
```

Press Enter.

**A browser window will open automatically** showing your dashboard! 🎉

---

## That's It! Your Dashboard is Running!

You should see:
- A beautiful dashboard with charts and tables
- Your data from Airtel, Wynk, and JioSaavn
- Interactive filters on the left side

**To stop the dashboard:** Press `Ctrl + C` in the PowerShell window.

---

## If Something Goes Wrong

### Error: "python is not recognized"
**Fix:** Python is not installed. Download from: https://www.python.org/downloads/
- Check "Add Python to PATH" when installing

### Error: "streamlit is not recognized"
**Fix:** Make sure you activated venv (you should see `(venv)` before the command line)

### Error: "No data loaded"
**Fix:** Make sure CSV files are in the `data` folder

---

## Need Help? Just Ask!

If you get stuck, tell me the exact error message and I'll help you fix it!

