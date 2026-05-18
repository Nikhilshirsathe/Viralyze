# 🚀 Deploy Viralyze AI to Streamlit Cloud

## ✅ Your Code is Already on GitHub!

**Repository**: https://github.com/Nikhilshirsathe/Viralyze
**Branch**: main

---

## 📋 Step-by-Step Deployment

### Step 1: Go to Streamlit Cloud
Visit: https://share.streamlit.io/

### Step 2: Sign In
- Click "Sign in"
- Choose "Continue with GitHub"
- Authorize Streamlit to access your GitHub

### Step 3: Deploy New App
1. Click "New app" button
2. You'll see three fields:

**Repository:**
```
Nikhilshirsathe/Viralyze
```

**Branch:**
```
main
```

**Main file path:**
```
app.py
```

### Step 4: Advanced Settings (Optional)
Click "Advanced settings" if you need to:
- Set Python version: 3.11 or 3.12 (not 3.13)
- Add secrets (not needed for this project)

### Step 5: Deploy!
Click "Deploy!" button

---

## ⏱️ Deployment Process

### What Happens:
1. ⏳ Streamlit clones your repository
2. ⏳ Installs dependencies from requirements.txt
3. ⏳ Loads your trained models
4. ⏳ Starts the app
5. ✅ Gives you a live URL!

**Time**: Usually 2-5 minutes

---

## 🎯 Your App URL

After deployment, you'll get a URL like:
```
https://viralyze-nikhilshirsathe.streamlit.app
```

Or:
```
https://nikhilshirsathe-viralyze-app-xxxxx.streamlit.app
```

---

## ⚠️ Important Notes

### Python Version Issue
If deployment fails with Python 3.13 error:

**Solution**: Add `.python-version` file to your repository

Create file:
```bash
echo "3.11" > .python-version
git add .python-version
git commit -m "Add Python version for Streamlit Cloud"
git push
```

Then redeploy on Streamlit Cloud.

---

## 🔧 If Deployment Fails

### Common Issues:

**1. Requirements Installation Error**
- Check requirements.txt has correct package names
- Remove version numbers if needed
- Streamlit Cloud uses latest compatible versions

**2. Model Files Too Large**
- GitHub has 100MB file limit
- If models are too large, users need to train locally
- Or use Git LFS

**3. Missing Dependencies**
- Ensure all imports in app.py are in requirements.txt
- Check for typos in package names

---

## 📝 Alternative: Manual Deployment Steps

### If automatic doesn't work:

1. **Fork Your Own Repo** (if needed)
   - Go to https://github.com/Nikhilshirsathe/Viralyze
   - Click "Fork" (top right)
   - This creates a copy under your account

2. **Connect to Streamlit**
   - Go to https://share.streamlit.io/
   - Sign in with GitHub
   - Grant permissions to access repositories

3. **Deploy from Fork**
   - Select your forked repository
   - Branch: main
   - File: app.py
   - Deploy

---

## 🎨 Customize Your App

### After Deployment:

**1. Custom URL** (if available)
- Go to app settings
- Change app URL
- Example: `viralyze-ai.streamlit.app`

**2. App Settings**
- Set app name: "Viralyze AI"
- Add description
- Set visibility (public/private)

**3. Share**
- Copy the URL
- Share with anyone!
- No installation needed for users

---

## 📊 What Users Will See

### Your Deployed App:
1. **Prediction Page**
   - Select algorithm
   - Enter: Platform, Region, Content Type, Hashtag
   - Get instant virality prediction

2. **Evaluation Page**
   - View all model performances
   - Compare accuracies
   - See confusion matrices

---

## 🔄 Update Your Deployed App

### When you make changes:

```bash
# Make changes to your code
git add .
git commit -m "Update app"
git push
```

**Streamlit Cloud automatically redeploys!**

---

## 🆘 Troubleshooting

### Error: "Repository not found"
- Ensure repository is public
- Check spelling: Nikhilshirsathe/Viralyze
- Verify you're signed in to correct GitHub account

### Error: "File not found: app.py"
- Verify app.py is in root directory
- Check branch is "main"
- Ensure file is pushed to GitHub

### Error: "Requirements installation failed"
- Check requirements.txt syntax
- Try removing version numbers
- Ensure all packages are available on PyPI

### Error: "App crashed"
- Check Streamlit Cloud logs
- Look for import errors
- Verify all model files are in repository

---

## 📱 Share Your App

### After Successful Deployment:

**Get the URL** from Streamlit Cloud dashboard

**Share it:**
- Add to your GitHub README
- Share on LinkedIn
- Include in your portfolio
- Send to professors/classmates

**Example README Update:**
```markdown
## 🚀 Live Demo
Try the app: https://your-app-url.streamlit.app
```

---

## 🎯 Quick Checklist

Before deploying, ensure:
- ✅ Code is on GitHub
- ✅ Repository is public
- ✅ app.py is in root directory
- ✅ requirements.txt exists
- ✅ All model files are committed
- ✅ Branch is "main"

---

## 🌟 Success!

Once deployed, your app will be:
- ✅ Live 24/7
- ✅ Accessible worldwide
- ✅ No installation needed
- ✅ Automatically updated
- ✅ Free to use!

---

## 📞 Need Help?

**Streamlit Documentation:**
https://docs.streamlit.io/streamlit-community-cloud

**Community Forum:**
https://discuss.streamlit.io/

**Your Repository:**
https://github.com/Nikhilshirsathe/Viralyze

---

**Good luck with your deployment! 🚀**