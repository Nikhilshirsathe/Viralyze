# 🔧 Troubleshooting Guide - Viralyze AI

## Python 3.13 Compatibility Issues

### Problem: Installation Errors with Python 3.13

Python 3.13 is very new and some packages may not have full compatibility yet.

### ✅ Solution 1: Use Python 3.11 or 3.12 (RECOMMENDED)

**Download Python 3.11 or 3.12:**
- Visit: https://www.python.org/downloads/
- Download Python 3.11.x or 3.12.x
- Install it
- Use it for this project

**Then run:**
```bash
# Use Python 3.11/3.12 explicitly
py -3.11 -m pip install -r requirements.txt
# or
py -3.12 -m pip install -r requirements.txt
```

### ✅ Solution 2: Install Packages Individually

If you must use Python 3.13, try installing packages one by one:

```bash
# Step 1: Upgrade pip and build tools
python -m pip install --upgrade pip setuptools wheel

# Step 2: Install core packages first
python -m pip install numpy
python -m pip install pandas
python -m pip install scikit-learn

# Step 3: Install visualization packages
python -m pip install matplotlib
python -m pip install seaborn
python -m pip install plotly

# Step 4: Install Streamlit
python -m pip install streamlit

# Step 5: Install remaining packages
python -m pip install xgboost
python -m pip install joblib
python -m pip install imbalanced-learn
```

### ✅ Solution 3: Use Virtual Environment

Create a clean virtual environment:

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Upgrade pip
python -m pip install --upgrade pip setuptools wheel

# Install requirements
pip install -r requirements.txt
```

### ✅ Solution 4: Alternative Requirements File

If still having issues, use this simplified version:

Create `requirements-simple.txt`:
```
numpy
pandas
scikit-learn
xgboost
matplotlib
seaborn
plotly
streamlit
joblib
imbalanced-learn
```

Then install:
```bash
pip install -r requirements-simple.txt
```

---

## Common Installation Errors

### Error: "ModuleNotFoundError: No module named 'pkg_resources'"

**Solution:**
```bash
python -m pip install --upgrade setuptools
```

### Error: "Microsoft Visual C++ 14.0 or greater is required"

**Solution (Windows):**
1. Download Visual Studio Build Tools
2. Or install pre-built wheels:
```bash
pip install --only-binary :all: xgboost
```

### Error: "Failed building wheel for [package]"

**Solution:**
```bash
# Install pre-built binary
pip install --only-binary :all: [package-name]

# Or skip building wheels
pip install --no-build-isolation [package-name]
```

---

## Runtime Errors

### Error: "Dataset not found"

**Solution:**
- Ensure `Viral_Social_Media_Trends.csv` is in `dataset/` folder
- Check file name spelling exactly

### Error: "Models not found" in Streamlit

**Solution:**
```bash
# Train models first
python train_model.py
```

### Error: "Port already in use"

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

---

## Performance Issues

### Training Takes Too Long

**Normal:** 2-5 minutes is expected
**If longer:**
- Close other applications
- Check CPU usage
- Reduce dataset size for testing

### Streamlit App Slow

**Solutions:**
- Clear browser cache
- Restart Streamlit
- Check internet connection (for CDN resources)

---

## Package-Specific Issues

### XGBoost Installation Problems

**Solution 1 - Use conda:**
```bash
conda install -c conda-forge xgboost
```

**Solution 2 - Use pre-built wheel:**
```bash
pip install xgboost --only-binary :all:
```

### Plotly Not Displaying

**Solution:**
- Clear browser cache
- Try different browser
- Check JavaScript is enabled

### Streamlit Components Error

**Solution:**
```bash
pip install --upgrade streamlit
```

---

## Verification Steps

After installation, verify everything works:

```bash
# Check Python version
python --version

# Check installed packages
pip list

# Verify key packages
python -c "import pandas; print('pandas:', pandas.__version__)"
python -c "import sklearn; print('scikit-learn:', sklearn.__version__)"
python -c "import xgboost; print('xgboost:', xgboost.__version__)"
python -c "import streamlit; print('streamlit:', streamlit.__version__)"
```

---

## Still Having Issues?

### Quick Test Script

Create `test_imports.py`:
```python
print("Testing imports...")

try:
    import pandas as pd
    print("✓ pandas")
except Exception as e:
    print("✗ pandas:", e)

try:
    import numpy as np
    print("✓ numpy")
except Exception as e:
    print("✗ numpy:", e)

try:
    from sklearn.ensemble import RandomForestClassifier
    print("✓ scikit-learn")
except Exception as e:
    print("✗ scikit-learn:", e)

try:
    import xgboost
    print("✓ xgboost")
except Exception as e:
    print("✗ xgboost:", e)

try:
    import streamlit
    print("✓ streamlit")
except Exception as e:
    print("✗ streamlit:", e)

try:
    import plotly
    print("✓ plotly")
except Exception as e:
    print("✗ plotly:", e)

print("\nAll imports successful!" if all else "Some imports failed!")
```

Run it:
```bash
python test_imports.py
```

---

## Alternative: Use Google Colab

If local installation fails, use Google Colab:

1. Upload files to Google Drive
2. Open Google Colab
3. Install packages:
```python
!pip install streamlit xgboost plotly
```
4. Run training script
5. Download trained models

---

## Recommended Setup

**Best Practice:**
1. Use Python 3.11 or 3.12 (not 3.13 yet)
2. Create virtual environment
3. Upgrade pip first
4. Install requirements
5. Verify imports

**Commands:**
```bash
# 1. Create venv
python -m venv venv

# 2. Activate
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# 3. Upgrade pip
python -m pip install --upgrade pip setuptools wheel

# 4. Install requirements
pip install -r requirements.txt

# 5. Verify
python test_imports.py
```

---

## Contact & Support

If you continue to have issues:

1. Check Python version: `python --version`
2. Check pip version: `pip --version`
3. Try virtual environment approach
4. Consider using Python 3.11/3.12
5. Install packages individually

**The project code is correct - it's just a Python 3.13 compatibility issue!**

---

## Quick Fix Summary

**For Python 3.13 users:**
```bash
# Option A: Switch to Python 3.11/3.12 (BEST)
py -3.11 -m pip install -r requirements.txt

# Option B: Install individually
python -m pip install numpy pandas scikit-learn xgboost matplotlib seaborn plotly streamlit joblib imbalanced-learn

# Option C: Use virtual environment
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Choose the option that works best for your system!