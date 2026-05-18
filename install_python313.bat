@echo off
echo ========================================
echo Viralyze AI - Python 3.13 Installation
echo ========================================
echo.

echo Step 1: Upgrading pip, setuptools, and wheel...
python -m pip install --upgrade pip setuptools wheel
echo.

echo Step 2: Installing core packages...
echo Installing numpy...
python -m pip install numpy
echo Installing pandas...
python -m pip install pandas
echo.

echo Step 3: Installing machine learning packages...
echo Installing scikit-learn...
python -m pip install scikit-learn
echo Installing xgboost...
python -m pip install xgboost
echo Installing imbalanced-learn...
python -m pip install imbalanced-learn
echo.

echo Step 4: Installing visualization packages...
echo Installing matplotlib...
python -m pip install matplotlib
echo Installing seaborn...
python -m pip install seaborn
echo Installing plotly...
python -m pip install plotly
echo.

echo Step 5: Installing Streamlit...
python -m pip install streamlit
echo.

echo Step 6: Installing utilities...
echo Installing joblib...
python -m pip install joblib
echo.

echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Run: python train_model.py
echo 2. Run: streamlit run app.py
echo.
pause

@REM Made with Bob
