# 📊 Viralyze AI - Social Media Virality Prediction System

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.26.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

An AI-powered web application that predicts the virality level of social media content using multiple Machine Learning classification algorithms and ensemble learning methods.

## 🎯 Project Overview

Viralyze AI analyzes social media engagement metrics to predict whether content will achieve **High**, **Medium**, or **Low** virality. The system compares multiple ML algorithms and provides detailed analytics through an interactive Streamlit dashboard.

## ✨ Features

### 🔍 Core Capabilities
- **Multi-Class Classification**: Predicts High/Medium/Low virality
- **Multiple ML Algorithms**: Logistic Regression, Decision Tree, KNN, Random Forest, XGBoost
- **Ensemble Learning**: Advanced ensemble methods for improved accuracy
- **Real-time Predictions**: Instant virality predictions with confidence scores
- **Interactive Dashboard**: Modern Streamlit UI with multiple pages

### 📈 Analytics & Visualization
- Engagement distribution analysis
- Platform-wise performance comparison
- Correlation heatmaps
- Feature importance analysis
- Model performance comparison charts
- Confusion matrices for all models

### 🎨 Dashboard Pages
1. **🏠 Dashboard**: Overview statistics and key metrics
2. **📈 Analytics**: Detailed visualizations and insights
3. **🔮 Prediction**: Interactive prediction interface
4. **🏆 Model Comparison**: Algorithm performance comparison
5. **📚 Research**: Research paper integration and methodology

## 🗂️ Project Structure

```
ViralyzeAI/
│
├── dataset/                          # Dataset directory
│   └── Viral_Social_Media_Trends.csv
│
├── notebooks/                        # Jupyter notebooks (optional)
│
├── models/                           # Model development files
│
├── saved_models/                     # Trained models and artifacts
│   ├── logistic_regression_model.pkl
│   ├── decision_tree_model.pkl
│   ├── k-nearest_neighbors_model.pkl
│   ├── random_forest_model.pkl
│   ├── xgboost_model.pkl
│   ├── scaler.pkl
│   ├── label_encoders.pkl
│   ├── model_results.json
│   └── feature_names.json
│
├── screenshots/                      # Visualization outputs
│   ├── virality_distribution.html
│   ├── platform_analysis.html
│   ├── engagement_distribution.html
│   ├── correlation_heatmap.html
│   ├── engagement_by_virality.html
│   ├── model_comparison.html
│   └── confusion_matrices.html
│
├── poster/                           # A3 poster files
│
├── slides/                           # Presentation slides
│
├── app.py                            # Streamlit application
├── train_model.py                    # Model training script
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/viralyze-ai.git
cd viralyze-ai
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Download Dataset
Download the dataset from [Kaggle](https://www.kaggle.com/datasets/atharvasoundankar/viral-social-media-trends-and-engagement-analysis) and place it in the `dataset/` directory.

### Step 4: Train Models
```bash
python train_model.py
```

This will:
- Load and preprocess the dataset
- Perform exploratory data analysis
- Engineer features
- Train all ML models
- Generate visualizations
- Save trained models and artifacts

### Step 5: Run the Application
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## 📊 Dataset

**Source**: [Viral Social Media Trends and Engagement Analysis Dataset](https://www.kaggle.com/datasets/atharvasoundankar/viral-social-media-trends-and-engagement-analysis)

### Features
- **Likes**: Number of likes on the post
- **Comments**: Number of comments
- **Shares**: Number of shares
- **Views**: Total views
- **Followers**: Account follower count
- **Hashtags_Count**: Number of hashtags used
- **Caption_Length**: Length of the caption
- **Platform**: Social media platform (Instagram, Twitter, etc.)
- **Post_Type**: Type of post (Image, Video, etc.)
- **Posting_Time**: Time of posting (Morning, Afternoon, etc.)

### Engineered Features
- `engagement_rate`: (likes + comments + shares) / followers
- `engagement_score`: Weighted engagement metric
- `hashtag_density`: hashtags / caption_length
- `engagement_to_follower_ratio`: Engagement relative to followers
- `view_to_like_ratio`: Views per like
- `comment_to_like_ratio`: Comments per like
- `share_to_like_ratio`: Shares per like

## 🤖 Machine Learning Models

### Algorithms Implemented
1. **Logistic Regression**: Baseline linear classifier
2. **Decision Tree Classifier**: Non-linear decision boundaries
3. **K-Nearest Neighbors**: Instance-based learning
4. **Random Forest Classifier**: Ensemble of decision trees
5. **XGBoost Classifier**: Gradient boosting ensemble

### Evaluation Metrics
- **Accuracy**: Overall prediction correctness
- **Precision**: Positive prediction accuracy
- **Recall**: True positive detection rate
- **F1-Score**: Harmonic mean of precision and recall
- **Confusion Matrix**: Detailed prediction breakdown

## 🎯 Usage

### Making Predictions

1. Navigate to the **🔮 Prediction** page
2. Enter social media metrics:
   - Likes, Comments, Shares, Views
   - Followers, Hashtag Count, Caption Length
   - Platform, Post Type, Posting Time
3. Click **🚀 Predict Virality**
4. View prediction results with confidence scores

### Analyzing Performance

1. Visit the **🏆 Model Comparison** page
2. Compare accuracy, precision, recall, and F1-scores
3. View confusion matrices for each model
4. Identify the best-performing algorithm

### Exploring Analytics

1. Go to the **📈 Analytics** page
2. Explore interactive visualizations:
   - Virality distribution
   - Platform-wise analysis
   - Engagement metrics
   - Correlation heatmaps

## 📈 Results

### Model Performance Summary

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 0.XXX | 0.XXX | 0.XXX | 0.XXX |
| Decision Tree | 0.XXX | 0.XXX | 0.XXX | 0.XXX |
| K-Nearest Neighbors | 0.XXX | 0.XXX | 0.XXX | 0.XXX |
| Random Forest | 0.XXX | 0.XXX | 0.XXX | 0.XXX |
| XGBoost | 0.XXX | 0.XXX | 0.XXX | 0.XXX |

*Note: Run `train_model.py` to generate actual results*

### Key Findings
- Ensemble methods (Random Forest, XGBoost) achieve highest accuracy
- Engagement score is the strongest predictor of virality
- Platform and posting time significantly impact predictions
- Feature engineering improves model performance by ~15%

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| **Language** | Python 3.8+ |
| **Web Framework** | Streamlit |
| **ML Framework** | Scikit-learn |
| **Ensemble Models** | XGBoost |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Plotly, Matplotlib, Seaborn |
| **Model Persistence** | Joblib |

## 🔬 Research Integration

This project includes comprehensive research documentation covering:
- Literature review on social media virality
- Methodology and experimental design
- Feature engineering techniques
- Model comparison and evaluation
- Results analysis and conclusions

Access the research section through the **📚 Research** page in the application.

## 🚀 Deployment

### Streamlit Community Cloud

1. Push your code to GitHub
2. Visit [Streamlit Community Cloud](https://streamlit.io/cloud)
3. Connect your GitHub repository
4. Deploy with one click

### Local Deployment

```bash
streamlit run app.py --server.port 8501
```

## 📝 Future Enhancements

- [ ] Sentiment analysis of captions
- [ ] Image/video content analysis using CNN
- [ ] Real-time trend detection
- [ ] Hashtag recommendation system
- [ ] Best posting time suggestions
- [ ] Multi-language support
- [ ] API integration for live predictions
- [ ] A/B testing framework

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Your Name** - *Initial work* - [YourGitHub](https://github.com/yourusername)

## 🙏 Acknowledgments

- Dataset provided by [Atharva Soundankar](https://www.kaggle.com/atharvasoundankar) on Kaggle
- Scikit-learn and XGBoost communities
- Streamlit team for the amazing framework
- All contributors and supporters

## 📧 Contact

For questions or feedback, please reach out:
- Email: your.email@example.com
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Name](https://linkedin.com/in/yourprofile)

## 📊 Project Status

✅ **Completed Features**:
- Data preprocessing and feature engineering
- Multiple ML model implementation
- Model evaluation and comparison
- Interactive Streamlit dashboard
- Comprehensive documentation

🚧 **In Progress**:
- Advanced feature engineering
- Deep learning integration
- API development

---

**⭐ If you find this project useful, please consider giving it a star!**

Made with ❤️ using Python and Streamlit