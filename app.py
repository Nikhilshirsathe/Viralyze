"""
Viralyze AI - Simplified Streamlit Dashboard
Prediction and Evaluation only
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib
import json
import os

# Page configuration
st.set_page_config(
    page_title="Viralyze AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #ff7f0e;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
        padding: 0.75rem;
        font-size: 1.1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Load models and artifacts
@st.cache_resource
def load_models():
    """Load all trained models and artifacts"""
    models = {}
    model_files = {
        'Logistic Regression': 'saved_models/logistic_regression_model.pkl',
        'Decision Tree': 'saved_models/decision_tree_model.pkl',
        'K-Nearest Neighbors': 'saved_models/k-nearest_neighbors_model.pkl',
        'Random Forest': 'saved_models/random_forest_model.pkl',
        'XGBoost': 'saved_models/xgboost_model.pkl'
    }
    
    for name, path in model_files.items():
        if os.path.exists(path):
            models[name] = joblib.load(path)
    
    scaler = joblib.load('saved_models/scaler.pkl') if os.path.exists('saved_models/scaler.pkl') else None
    label_encoders = joblib.load('saved_models/label_encoders.pkl') if os.path.exists('saved_models/label_encoders.pkl') else None
    
    with open('saved_models/model_results.json', 'r') as f:
        results = json.load(f)
    
    return models, scaler, label_encoders, results

# Sidebar
def sidebar():
    """Create sidebar with algorithm selection"""
    st.sidebar.markdown('<h1 style="color: #1f77b4;">📊 Viralyze AI</h1>', unsafe_allow_html=True)
    st.sidebar.markdown("---")
    
    # Algorithm selection
    st.sidebar.markdown("### Select Algorithm")
    algorithm = st.sidebar.selectbox(
        "Choose ML Algorithm:",
        ["Random Forest", "XGBoost", "Logistic Regression", "Decision Tree", "K-Nearest Neighbors"],
        help="Select the machine learning algorithm for prediction"
    )
    
    # Page selection
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Navigation")
    page = st.sidebar.radio(
        "Go to:",
        ["🔮 Prediction", "📊 Evaluation"]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### About")
    st.sidebar.info(
        "Viralyze AI predicts social media content virality using "
        "Machine Learning algorithms."
    )
    
    return page, algorithm

# Prediction Page
def prediction_page(selected_algorithm):
    """Virality prediction interface"""
    st.markdown('<div class="main-header">🔮 Virality Prediction</div>', unsafe_allow_html=True)
    
    try:
        models, scaler, label_encoders, results = load_models()
    except Exception as e:
        st.error(f"Error loading models: {e}")
        st.info("Please run train_model.py first to train the models.")
        return
    
    st.markdown(f"### Using: **{selected_algorithm}**")
    st.markdown("---")
    
    # Input form
    st.markdown("### Enter Social Media Metrics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        platform = st.selectbox("📱 Platform", ["TikTok", "Instagram", "Twitter", "YouTube"])
        region = st.selectbox("🌍 Region", ["UK", "India", "Brazil", "Australia", "Japan", "Germany", "Canada", "USA"])
    
    with col2:
        content_type = st.selectbox("📄 Content Type", ["Video", "Shorts", "Post", "Tweet", "Live Stream", "Reel"])
        hashtag = st.selectbox("#️⃣ Hashtag", ["#Challenge", "#Education", "#Dance", "#Comedy", "#Gaming", "#Music", "#Viral", "#Fitness", "#Tech", "#Fashion"])
    
    st.markdown("---")
    
    if st.button("🚀 Predict Virality", type="primary"):
        # Get average values for the selected combination
        # For demo purposes, we'll use typical values
        views = 2500000
        likes = 250000
        shares = 50000
        comments = 25000
        
        # Calculate engineered features
        total_engagement = likes + comments + shares
        engagement_rate = total_engagement / (views + 1)
        engagement_score = likes * 1.0 + comments * 2.0 + shares * 3.0 + views * 0.1
        view_to_like_ratio = views / (likes + 1)
        comment_to_like_ratio = comments / (likes + 1)
        share_to_like_ratio = shares / (likes + 1)
        likes_per_view = likes / (views + 1)
        comments_per_view = comments / (views + 1)
        shares_per_view = shares / (views + 1)
        
        # Encode categorical features
        try:
            platform_encoded = label_encoders['Platform'].transform([platform])[0]
            content_type_encoded = label_encoders['Content_Type'].transform([content_type])[0]
            region_encoded = label_encoders['Region'].transform([region])[0]
            hashtag_encoded = label_encoders['Hashtag'].transform([hashtag])[0]
        except:
            st.error("Error encoding features. Please check your inputs.")
            return
        
        # Create feature array
        features = [
            views, likes, shares, comments,
            total_engagement, engagement_rate, engagement_score,
            view_to_like_ratio, comment_to_like_ratio, share_to_like_ratio,
            likes_per_view, comments_per_view, shares_per_view,
            platform_encoded, content_type_encoded, region_encoded, hashtag_encoded
        ]
        
        # Scale features
        features_scaled = scaler.transform([features])
        
        # Get prediction from selected model
        model = models[selected_algorithm]
        pred = model.predict(features_scaled)[0]
        pred_proba = model.predict_proba(features_scaled)[0]
        pred_label = label_encoders['target'].inverse_transform([pred])[0]
        confidence = max(pred_proba) * 100
        
        # Display result
        st.markdown("---")
        st.markdown("### 🎯 Prediction Result")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            virality_color = {
                'High': '🔥',
                'Medium': '⚡',
                'Low': '💤'
            }
            
            color_map = {
                'High': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                'Medium': 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
                'Low': 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)'
            }
            
            st.markdown(f"""
                <div style='text-align: center; padding: 2rem; background: {color_map[pred_label]}; 
                            border-radius: 1rem; color: white;'>
                    <h1 style='font-size: 4rem; margin: 0;'>{virality_color[pred_label]}</h1>
                    <h2 style='margin: 0.5rem 0;'>{pred_label} Virality</h2>
                    <p style='font-size: 1.5rem; margin: 0;'>Confidence: {confidence:.1f}%</p>
                    <p style='font-size: 0.9rem; margin-top: 1rem; opacity: 0.9;'>Algorithm: {selected_algorithm}</p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Show input summary
        st.markdown("### 📋 Input Summary")
        input_df = pd.DataFrame({
            'Feature': ['Platform', 'Region', 'Content Type', 'Hashtag'],
            'Value': [platform, region, content_type, hashtag]
        })
        st.dataframe(input_df, use_container_width=True, hide_index=True)
        
        # Show probability distribution
        st.markdown("### 📊 Probability Distribution")
        prob_df = pd.DataFrame({
            'Virality Level': label_encoders['target'].classes_,
            'Probability': pred_proba * 100
        })
        fig = px.bar(prob_df, x='Virality Level', y='Probability',
                    color='Virality Level',
                    title=f'Prediction Probabilities - {selected_algorithm}',
                    labels={'Probability': 'Probability (%)'},
                    color_discrete_map={'High': '#667eea', 'Medium': '#f5576c', 'Low': '#4facfe'})
        st.plotly_chart(fig, use_container_width=True)

# Evaluation Page
def evaluation_page():
    """Model evaluation and comparison"""
    st.markdown('<div class="main-header">📊 Model Evaluation</div>', unsafe_allow_html=True)
    
    try:
        models, scaler, label_encoders, results = load_models()
    except Exception as e:
        st.error(f"Error loading results: {e}")
        return
    
    # Performance metrics table
    st.markdown("### 📈 Model Performance Comparison")
    
    metrics_df = pd.DataFrame({
        'Model': list(results.keys()),
        'Accuracy': [f"{r['accuracy']:.4f}" for r in results.values()],
        'Precision': [f"{r['precision']:.4f}" for r in results.values()],
        'Recall': [f"{r['recall']:.4f}" for r in results.values()],
        'F1-Score': [f"{r['f1_score']:.4f}" for r in results.values()]
    })
    
    # Highlight best model
    best_model = max(results, key=lambda x: results[x]['accuracy'])
    
    st.dataframe(
        metrics_df.style.apply(
            lambda x: ['background-color: #90EE90' if x['Model'] == best_model else '' for _ in x],
            axis=1
        ),
        use_container_width=True,
        hide_index=True
    )
    
    st.success(f"🏆 **Best Model:** {best_model} with accuracy of {results[best_model]['accuracy']:.4f}")
    
    st.markdown("---")
    
    # Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Accuracy Comparison")
        acc_df = pd.DataFrame({
            'Model': list(results.keys()),
            'Accuracy': [r['accuracy'] for r in results.values()]
        })
        fig = px.bar(acc_df, x='Model', y='Accuracy',
                    title='Model Accuracy Comparison',
                    color='Accuracy',
                    color_continuous_scale='Blues')
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📈 All Metrics Comparison")
        metrics_long = pd.DataFrame({
            'Model': list(results.keys()) * 4,
            'Metric': ['Accuracy'] * len(results) + ['Precision'] * len(results) + 
                     ['Recall'] * len(results) + ['F1-Score'] * len(results),
            'Score': [r['accuracy'] for r in results.values()] +
                    [r['precision'] for r in results.values()] +
                    [r['recall'] for r in results.values()] +
                    [r['f1_score'] for r in results.values()]
        })
        fig = px.line(metrics_long, x='Model', y='Score', color='Metric',
                     title='All Metrics Comparison',
                     markers=True)
        fig.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Confusion Matrices
    st.markdown("### 🎯 Confusion Matrices")
    
    # Select model to view
    selected_model = st.selectbox("Select Model:", list(results.keys()))
    
    cm = np.array(results[selected_model]['confusion_matrix'])
    
    fig = px.imshow(cm,
                    labels=dict(x="Predicted", y="Actual", color="Count"),
                    x=label_encoders['target'].classes_,
                    y=label_encoders['target'].classes_,
                    title=f'Confusion Matrix - {selected_model}',
                    color_continuous_scale='Blues',
                    text_auto=True)
    fig.update_layout(width=600, height=600)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.plotly_chart(fig, use_container_width=True)
    
    # Model insights
    st.markdown("---")
    st.markdown("### 💡 Key Insights")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Best Accuracy", f"{max(r['accuracy'] for r in results.values()):.2%}")
    
    with col2:
        avg_accuracy = sum(r['accuracy'] for r in results.values()) / len(results)
        st.metric("Average Accuracy", f"{avg_accuracy:.2%}")
    
    with col3:
        st.metric("Models Trained", len(results))

# Main application
def main():
    """Main application logic"""
    page, algorithm = sidebar()
    
    if page == "🔮 Prediction":
        prediction_page(algorithm)
    elif page == "📊 Evaluation":
        evaluation_page()

if __name__ == "__main__":
    main()

# Made with Bob
