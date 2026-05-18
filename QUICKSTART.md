# 🚀 Viralyze AI - Quick Start Guide

Get up and running with Viralyze AI in 5 minutes!

## ⚡ Quick Setup

### 1. Install Dependencies (1 minute)
```bash
pip install -r requirements.txt
```

### 2. Train Models (2-3 minutes)
```bash
python train_model.py
```

This will:
- ✅ Load and preprocess data
- ✅ Create visualizations
- ✅ Train 5 ML models
- ✅ Save everything to `saved_models/` and `screenshots/`

### 3. Launch Application (30 seconds)
```bash
streamlit run app.py
```

Your browser will automatically open to `http://localhost:8501`

## 📱 Using the Application

### Dashboard Page 🏠
- View total posts analyzed
- See virality distribution
- Check engagement trends
- Analyze platform performance

### Analytics Page 📈
- Explore interactive visualizations
- View correlation heatmaps
- Analyze engagement patterns
- Compare platform metrics

### Prediction Page 🔮
1. Enter your social media metrics:
   - Likes, Comments, Shares, Views
   - Followers, Hashtags, Caption Length
   - Platform, Post Type, Posting Time

2. Click "🚀 Predict Virality"

3. Get instant results:
   - Virality level (High/Medium/Low)
   - Confidence percentage
   - Predictions from all models

### Model Comparison Page 🏆
- Compare all 5 algorithms
- View accuracy, precision, recall, F1-scores
- Analyze confusion matrices
- Identify best-performing model

### Research Page 📚
- Read methodology
- Understand feature engineering
- Review results and conclusions

## 💡 Tips

### For Best Predictions:
- Use realistic engagement numbers
- Match platform to post type
- Consider posting time impact
- Include appropriate hashtag count

### Understanding Results:
- **High Virality**: 🔥 Excellent engagement potential
- **Medium Virality**: ⚡ Good engagement expected
- **Low Virality**: 💤 Limited reach predicted

### Model Selection:
- The system automatically uses the best-performing model
- You can see predictions from all models for comparison
- Ensemble methods (Random Forest, XGBoost) typically perform best

## 🔧 Troubleshooting

### Models Not Found?
```bash
# Re-run training
python train_model.py
```

### Port Already in Use?
```bash
# Use different port
streamlit run app.py --server.port 8502
```

### Missing Dependencies?
```bash
# Reinstall requirements
pip install -r requirements.txt --upgrade
```

## 📊 Sample Prediction

Try these values for a quick test:

```
Likes: 5000
Comments: 250
Shares: 100
Views: 50000
Followers: 25000
Hashtags: 8
Caption Length: 150
Platform: Instagram
Post Type: Image
Posting Time: Evening
```

Expected Result: **High Virality** 🔥

## 🎯 Next Steps

1. ✅ Explore all dashboard pages
2. ✅ Try different prediction scenarios
3. ✅ Compare model performances
4. ✅ Analyze your own social media data
5. ✅ Customize and extend the system

## 📞 Need Help?

- Check the main [README.md](README.md) for detailed documentation
- Review the Research page in the app for methodology
- Open an issue on GitHub for bugs or questions

---

**Happy Predicting! 🚀**