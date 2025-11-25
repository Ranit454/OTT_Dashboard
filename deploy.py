"""
Quick Deployment Helper Script
===============================
This script helps prepare your project for deployment to Streamlit Cloud.
Run this before pushing to GitHub.
"""

import os
import shutil

def check_deployment_readiness():
    """Check if project is ready for deployment."""
    print("=" * 60)
    print("DEPLOYMENT READINESS CHECK")
    print("=" * 60)
    
    issues = []
    warnings = []
    
    # Check 1: Data directory exists
    if not os.path.exists("data"):
        issues.append("❌ 'data' directory not found!")
    else:
        print("✓ Data directory exists")
        
        # Check CSV files
        csv_files = ["airtel-report.csv", "wynk-report.csv", "jiosaavn-report.csv"]
        missing_files = []
        for csv_file in csv_files:
            if not os.path.exists(f"data/{csv_file}"):
                missing_files.append(csv_file)
        
        if missing_files:
            issues.append(f"❌ Missing CSV files: {', '.join(missing_files)}")
        else:
            print("✓ All CSV files present")
    
    # Check 2: Requirements.txt exists
    if not os.path.exists("requirements.txt"):
        issues.append("❌ requirements.txt not found!")
    else:
        print("✓ requirements.txt exists")
    
    # Check 3: App file exists
    if not os.path.exists("src/app.py"):
        issues.append("❌ src/app.py not found!")
    else:
        print("✓ src/app.py exists")
    
    # Check 4: Git initialized
    if not os.path.exists(".git"):
        warnings.append("⚠️ Git not initialized. Run: git init")
    else:
        print("✓ Git repository initialized")
    
    # Summary
    print("\n" + "=" * 60)
    if issues:
        print("❌ ISSUES FOUND (must fix before deployment):")
        for issue in issues:
            print(f"  {issue}")
        return False
    else:
        print("✓ All checks passed!")
        if warnings:
            print("\n⚠️ WARNINGS:")
            for warning in warnings:
                print(f"  {warning}")
        return True


def create_streamlit_cloud_config():
    """Create configuration file for Streamlit Cloud."""
    print("\n" + "=" * 60)
    print("CREATING STREAMLIT CLOUD CONFIG")
    print("=" * 60)
    
    # Create .streamlit directory if it doesn't exist
    if not os.path.exists(".streamlit"):
        os.makedirs(".streamlit")
        print("✓ Created .streamlit directory")
    
    # Check if config.toml exists
    if os.path.exists(".streamlit/config.toml"):
        print("✓ .streamlit/config.toml already exists")
    else:
        print("⚠️ .streamlit/config.toml not found (optional)")
    
    print("\n✓ Configuration ready!")


if __name__ == "__main__":
    print("\n🚀 OTT Analytics Dashboard - Deployment Helper\n")
    
    # Run checks
    is_ready = check_deployment_readiness()
    
    if is_ready:
        create_streamlit_cloud_config()
        
        print("\n" + "=" * 60)
        print("NEXT STEPS FOR DEPLOYMENT:")
        print("=" * 60)
        print("""
1. Create a GitHub repository (if not done):
   - Go to https://github.com
   - Click "New repository"
   - Make it PUBLIC (required for free Streamlit Cloud)

2. Push your code to GitHub:
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
   git push -u origin main

3. Deploy to Streamlit Cloud:
   - Go to https://share.streamlit.io
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Main file: src/app.py
   - Click "Deploy"

4. Your dashboard will be live at:
   https://YOUR_APP_NAME.streamlit.app

For detailed instructions, see DEPLOYMENT.md
        """)
    else:
        print("\n" + "=" * 60)
        print("❌ Please fix the issues above before deploying!")
        print("=" * 60)

