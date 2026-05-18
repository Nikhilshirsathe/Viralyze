# 🚀 Push Viralyze AI to GitHub

## Repository: https://github.com/Nikhilshirsathe/Viralyze

---

## 📋 Step-by-Step Guide

### Step 1: Initialize Git (if not already done)
```bash
git init
```

### Step 2: Add Remote Repository
```bash
git remote add origin https://github.com/Nikhilshirsathe/Viralyze.git
```

### Step 3: Check Current Status
```bash
git status
```

### Step 4: Add All Files
```bash
git add .
```

### Step 5: Commit Changes
```bash
git commit -m "Initial commit: Complete Viralyze AI project with ML models and Streamlit app"
```

### Step 6: Push to GitHub
```bash
git push -u origin main
```

**If your default branch is 'master':**
```bash
git push -u origin master
```

---

## 🔧 If Repository Already Exists

### Option 1: Force Push (if you want to replace everything)
```bash
git push -u origin main --force
```

### Option 2: Pull First, Then Push
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

---

## 📦 What Will Be Pushed

### Core Files:
- ✅ train_model.py
- ✅ app.py
- ✅ requirements.txt
- ✅ install_python313.bat

### Documentation:
- ✅ README.md
- ✅ QUICKSTART.md
- ✅ PROJECT_SUMMARY.md
- ✅ INSTRUCTIONS.md
- ✅ TROUBLESHOOTING.md
- ✅ GIT_PUSH_GUIDE.md
- ✅ LICENSE

### Presentation:
- ✅ slides/presentation.md
- ✅ poster/poster_template.md

### Configuration:
- ✅ .gitignore
- ✅ .streamlit/config.toml

### Generated Files (optional):
- ⚠️ saved_models/ (large files - see note below)
- ⚠️ screenshots/ (HTML files)
- ⚠️ dataset/ (CSV file - see note below)

---

## ⚠️ Important Notes

### Large Files

**Dataset (CSV):**
- The dataset is already in .gitignore
- Users should download it from Kaggle
- Add download link in README

**Trained Models:**
- Models are in .gitignore by default
- Users can train models themselves using `train_model.py`
- Or you can use Git LFS for large files

### If You Want to Include Models:

**Option 1: Remove from .gitignore**
Edit `.gitignore` and remove or comment out:
```
# saved_models/*.pkl
```

**Option 2: Use Git LFS (for files > 100MB)**
```bash
git lfs install
git lfs track "*.pkl"
git add .gitattributes
git add saved_models/*.pkl
git commit -m "Add trained models with Git LFS"
git push
```

---

## 🔐 Authentication

### If Asked for Credentials:

**Username:** Your GitHub username

**Password:** Use Personal Access Token (not your GitHub password)

**Create Token:**
1. Go to GitHub.com
2. Settings → Developer settings → Personal access tokens
3. Generate new token (classic)
4. Select scopes: `repo` (full control)
5. Copy the token
6. Use it as password when pushing

---

## 📝 Complete Command Sequence

```bash
# Navigate to project directory
cd c:/Users/Nikhi/OneDrive/Desktop/virality

# Initialize git (if needed)
git init

# Add remote
git remote add origin https://github.com/Nikhilshirsathe/Viralyze.git

# Check status
git status

# Add all files
git add .

# Commit
git commit -m "Complete Viralyze AI: ML models, Streamlit app, documentation"

# Push to GitHub
git push -u origin main
```

---

## 🎯 After Pushing

### Update README on GitHub:
1. Add project description
2. Add screenshots
3. Add live demo link (if deployed)
4. Add installation instructions

### Add Topics/Tags:
- machine-learning
- streamlit
- social-media
- virality-prediction
- python
- data-science
- xgboost
- random-forest

### Create Releases:
1. Go to Releases
2. Create new release
3. Tag: v1.0.0
4. Title: "Viralyze AI v1.0 - Initial Release"
5. Description: Project features and capabilities

---

## 🌟 Optional: Deploy to Streamlit Cloud

### After Pushing to GitHub:

1. Go to https://streamlit.io/cloud
2. Sign in with GitHub
3. Click "New app"
4. Select repository: Nikhilshirsathe/Viralyze
5. Branch: main
6. Main file: app.py
7. Click "Deploy"

**Note:** You'll need to train models first or include them in the repo.

---

## ✅ Verification

### After Pushing, Verify:
1. Go to https://github.com/Nikhilshirsathe/Viralyze
2. Check all files are there
3. Check README displays correctly
4. Test clone: `git clone https://github.com/Nikhilshirsathe/Viralyze.git`

---

## 🆘 Troubleshooting

### Error: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/Nikhilshirsathe/Viralyze.git
```

### Error: "failed to push some refs"
```bash
git pull origin main --allow-unrelated-histories
git push -u origin main
```

### Error: "Permission denied"
- Use Personal Access Token instead of password
- Or set up SSH keys

---

## 📞 Need Help?

If you encounter issues:
1. Check GitHub status: https://www.githubstatus.com/
2. Verify your internet connection
3. Ensure you have write access to the repository
4. Try using GitHub Desktop as alternative

---

**Good luck with your push! 🚀**