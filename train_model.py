"""
Viralyze AI - Model Training Script
Handles data preprocessing, EDA, feature engineering, and ML model training
"""

import sys
import io

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Machine Learning Libraries
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

# Metrics
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                            f1_score, confusion_matrix, classification_report)

# Model Persistence
import joblib
import json
import os

class ViralyzeAI:
    """Main class for Viralyze AI training pipeline"""
    
    def __init__(self, dataset_path='dataset/Viral_Social_Media_Trends.csv'):
        """Initialize the ViralyzeAI system"""
        self.dataset_path = dataset_path
        self.df = None
        self.df_processed = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.scaler = None
        self.label_encoders = {}
        self.models = {}
        self.results = {}
        
        # Create directories if they don't exist
        os.makedirs('saved_models', exist_ok=True)
        os.makedirs('screenshots', exist_ok=True)
        
    def load_data(self):
        """Load the dataset"""
        print("=" * 80)
        print("LOADING DATASET")
        print("=" * 80)
        
        self.df = pd.read_csv(self.dataset_path)
        print(f"\n✓ Dataset loaded successfully!")
        print(f"  Shape: {self.df.shape}")
        print(f"  Columns: {list(self.df.columns)}")
        
        return self.df
    
    def explore_data(self):
        """Perform initial data exploration"""
        print("\n" + "=" * 80)
        print("DATA EXPLORATION")
        print("=" * 80)
        
        print("\n1. Dataset Info:")
        print(self.df.info())
        
        print("\n2. First 5 rows:")
        print(self.df.head())
        
        print("\n3. Statistical Summary:")
        print(self.df.describe())
        
        print("\n4. Missing Values:")
        missing = self.df.isnull().sum()
        print(missing[missing > 0] if missing.sum() > 0 else "No missing values!")
        
        print("\n5. Duplicate Rows:")
        duplicates = self.df.duplicated().sum()
        print(f"  Total duplicates: {duplicates}")
        
        return self.df
    
    def preprocess_data(self):
        """Preprocess the dataset"""
        print("\n" + "=" * 80)
        print("DATA PREPROCESSING")
        print("=" * 80)
        
        self.df_processed = self.df.copy()
        
        # 1. Handle missing values
        print("\n1. Handling missing values...")
        if self.df_processed.isnull().sum().sum() > 0:
            # Fill numerical columns with median
            num_cols = self.df_processed.select_dtypes(include=[np.number]).columns
            for col in num_cols:
                if self.df_processed[col].isnull().sum() > 0:
                    self.df_processed[col].fillna(self.df_processed[col].median(), inplace=True)
            
            # Fill categorical columns with mode
            cat_cols = self.df_processed.select_dtypes(include=['object']).columns
            for col in cat_cols:
                if self.df_processed[col].isnull().sum() > 0:
                    self.df_processed[col].fillna(self.df_processed[col].mode()[0], inplace=True)
            print("  ✓ Missing values handled")
        else:
            print("  ✓ No missing values found")
        
        # 2. Remove duplicates
        print("\n2. Removing duplicates...")
        before = len(self.df_processed)
        self.df_processed.drop_duplicates(inplace=True)
        after = len(self.df_processed)
        print(f"  ✓ Removed {before - after} duplicate rows")
        
        # 3. Feature Engineering
        print("\n3. Feature Engineering...")
        self.df_processed = self.create_features(self.df_processed)
        print("  ✓ New features created")
        
        print(f"\n✓ Preprocessing complete! Final shape: {self.df_processed.shape}")
        
        return self.df_processed
    
    def create_features(self, df):
        """Create engineered features"""
        
        # Total Engagement
        df['total_engagement'] = df['Likes'] + df['Comments'] + df['Shares']
        
        # Engagement Rate (relative to views)
        df['engagement_rate'] = df['total_engagement'] / (df['Views'] + 1)
        
        # Engagement Score (weighted)
        df['engagement_score'] = (
            df['Likes'] * 1.0 +
            df['Comments'] * 2.0 +
            df['Shares'] * 3.0 +
            df['Views'] * 0.1
        )
        
        # View to Like Ratio
        df['view_to_like_ratio'] = df['Views'] / (df['Likes'] + 1)
        
        # Comment to Like Ratio
        df['comment_to_like_ratio'] = df['Comments'] / (df['Likes'] + 1)
        
        # Share to Like Ratio
        df['share_to_like_ratio'] = df['Shares'] / (df['Likes'] + 1)
        
        # Likes per View
        df['likes_per_view'] = df['Likes'] / (df['Views'] + 1)
        
        # Comments per View
        df['comments_per_view'] = df['Comments'] / (df['Views'] + 1)
        
        # Shares per View
        df['shares_per_view'] = df['Shares'] / (df['Views'] + 1)
        
        # Use existing Engagement_Level as virality_category
        df['virality_category'] = df['Engagement_Level']
        
        return df
    
    def perform_eda(self):
        """Perform Exploratory Data Analysis with visualizations"""
        print("\n" + "=" * 80)
        print("EXPLORATORY DATA ANALYSIS")
        print("=" * 80)
        
        # Set style
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 6)
        
        # 1. Virality Distribution
        print("\n1. Creating Virality Distribution chart...")
        fig = px.pie(self.df_processed, names='virality_category', 
                     title='Virality Category Distribution',
                     color_discrete_sequence=px.colors.qualitative.Set3)
        fig.write_html('screenshots/virality_distribution.html')
        print("  ✓ Saved: screenshots/virality_distribution.html")
        
        # 2. Platform-wise Analysis
        print("\n2. Creating Platform-wise Analysis...")
        if 'Platform' in self.df_processed.columns:
            platform_virality = pd.crosstab(self.df_processed['Platform'], 
                                           self.df_processed['virality_category'])
            fig = px.bar(platform_virality, barmode='group',
                        title='Virality by Platform',
                        labels={'value': 'Count', 'Platform': 'Platform'})
            fig.write_html('screenshots/platform_analysis.html')
            print("  ✓ Saved: screenshots/platform_analysis.html")
        
        # 3. Engagement Metrics Distribution
        print("\n3. Creating Engagement Metrics Distribution...")
        fig = make_subplots(rows=2, cols=2, 
                           subplot_titles=('Likes Distribution', 'Comments Distribution',
                                         'Shares Distribution', 'Views Distribution'))
        
        fig.add_trace(go.Histogram(x=self.df_processed['Likes'], name='Likes'), row=1, col=1)
        fig.add_trace(go.Histogram(x=self.df_processed['Comments'], name='Comments'), row=1, col=2)
        fig.add_trace(go.Histogram(x=self.df_processed['Shares'], name='Shares'), row=2, col=1)
        fig.add_trace(go.Histogram(x=self.df_processed['Views'], name='Views'), row=2, col=2)
        
        fig.update_layout(height=800, showlegend=False, title_text="Engagement Metrics Distribution")
        fig.write_html('screenshots/engagement_distribution.html')
        print("  ✓ Saved: screenshots/engagement_distribution.html")
        
        # 4. Correlation Heatmap
        print("\n4. Creating Correlation Heatmap...")
        numeric_cols = self.df_processed.select_dtypes(include=[np.number]).columns
        correlation_matrix = self.df_processed[numeric_cols].corr()
        
        fig = px.imshow(correlation_matrix, 
                       text_auto='.2f',
                       aspect='auto',
                       title='Feature Correlation Heatmap',
                       color_continuous_scale='RdBu_r')
        fig.write_html('screenshots/correlation_heatmap.html')
        print("  ✓ Saved: screenshots/correlation_heatmap.html")
        
        # 5. Engagement Score by Virality
        print("\n5. Creating Engagement Score Analysis...")
        fig = px.box(self.df_processed, x='virality_category', y='engagement_score',
                    title='Engagement Score by Virality Category',
                    color='virality_category')
        fig.write_html('screenshots/engagement_by_virality.html')
        print("  ✓ Saved: screenshots/engagement_by_virality.html")
        
        print("\n✓ EDA complete! All visualizations saved to screenshots/")
    
    def prepare_features(self):
        """Prepare features for model training"""
        print("\n" + "=" * 80)
        print("FEATURE PREPARATION")
        print("=" * 80)
        
        # Select features for training (based on actual dataset)
        feature_columns = ['Views', 'Likes', 'Shares', 'Comments',
                          'total_engagement', 'engagement_rate', 'engagement_score',
                          'view_to_like_ratio', 'comment_to_like_ratio', 'share_to_like_ratio',
                          'likes_per_view', 'comments_per_view', 'shares_per_view']
        
        # Add categorical features if they exist
        categorical_features = []
        if 'Platform' in self.df_processed.columns:
            categorical_features.append('Platform')
        if 'Content_Type' in self.df_processed.columns:
            categorical_features.append('Content_Type')
        if 'Region' in self.df_processed.columns:
            categorical_features.append('Region')
        if 'Hashtag' in self.df_processed.columns:
            categorical_features.append('Hashtag')
        
        # Encode categorical features
        df_encoded = self.df_processed.copy()
        for col in categorical_features:
            le = LabelEncoder()
            df_encoded[col + '_encoded'] = le.fit_transform(df_encoded[col])
            self.label_encoders[col] = le
            feature_columns.append(col + '_encoded')
        
        # Prepare X and y
        X = df_encoded[feature_columns]
        y = df_encoded['virality_category']
        
        # Encode target variable
        le_target = LabelEncoder()
        y_encoded = le_target.fit_transform(y)
        self.label_encoders['target'] = le_target
        
        # Split data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
        )
        
        # Scale features
        self.scaler = StandardScaler()
        self.X_train = self.scaler.fit_transform(self.X_train)
        self.X_test = self.scaler.transform(self.X_test)
        
        print(f"\n✓ Features prepared!")
        print(f"  Training set: {self.X_train.shape}")
        print(f"  Test set: {self.X_test.shape}")
        print(f"  Features: {len(feature_columns)}")
        print(f"  Classes: {list(le_target.classes_)}")
        
        return self.X_train, self.X_test, self.y_train, self.y_test
    
    def train_models(self):
        """Train multiple ML models"""
        print("\n" + "=" * 80)
        print("MODEL TRAINING")
        print("=" * 80)
        
        # Define models
        models_to_train = {
            'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
            'Decision Tree': DecisionTreeClassifier(random_state=42),
            'K-Nearest Neighbors': KNeighborsClassifier(n_neighbors=5),
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'XGBoost': XGBClassifier(n_estimators=100, random_state=42, eval_metric='mlogloss')
        }
        
        # Train each model
        for name, model in models_to_train.items():
            print(f"\n{name}:")
            print("-" * 40)
            
            # Train
            model.fit(self.X_train, self.y_train)
            
            # Predict
            y_pred = model.predict(self.X_test)
            
            # Evaluate
            accuracy = accuracy_score(self.y_test, y_pred)
            precision = precision_score(self.y_test, y_pred, average='weighted', zero_division=0)
            recall = recall_score(self.y_test, y_pred, average='weighted', zero_division=0)
            f1 = f1_score(self.y_test, y_pred, average='weighted', zero_division=0)
            
            # Store results
            self.models[name] = model
            self.results[name] = {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': f1,
                'confusion_matrix': confusion_matrix(self.y_test, y_pred).tolist(),
                'predictions': y_pred.tolist()
            }
            
            print(f"  Accuracy:  {accuracy:.4f}")
            print(f"  Precision: {precision:.4f}")
            print(f"  Recall:    {recall:.4f}")
            print(f"  F1-Score:  {f1:.4f}")
        
        print("\n✓ All models trained successfully!")
        
        return self.models, self.results
    
    def evaluate_models(self):
        """Create detailed evaluation visualizations"""
        print("\n" + "=" * 80)
        print("MODEL EVALUATION")
        print("=" * 80)
        
        # 1. Model Comparison Chart
        print("\n1. Creating Model Comparison Chart...")
        metrics_df = pd.DataFrame({
            'Model': list(self.results.keys()),
            'Accuracy': [r['accuracy'] for r in self.results.values()],
            'Precision': [r['precision'] for r in self.results.values()],
            'Recall': [r['recall'] for r in self.results.values()],
            'F1-Score': [r['f1_score'] for r in self.results.values()]
        })
        
        fig = px.bar(metrics_df.melt(id_vars='Model', var_name='Metric', value_name='Score'),
                    x='Model', y='Score', color='Metric', barmode='group',
                    title='Model Performance Comparison')
        fig.write_html('screenshots/model_comparison.html')
        print("  ✓ Saved: screenshots/model_comparison.html")
        
        # 2. Confusion Matrices
        print("\n2. Creating Confusion Matrices...")
        fig = make_subplots(rows=2, cols=3, 
                           subplot_titles=list(self.results.keys()),
                           specs=[[{'type': 'heatmap'}, {'type': 'heatmap'}, {'type': 'heatmap'}],
                                 [{'type': 'heatmap'}, {'type': 'heatmap'}, None]])
        
        positions = [(1,1), (1,2), (1,3), (2,1), (2,2)]
        for idx, (name, result) in enumerate(self.results.items()):
            cm = result['confusion_matrix']
            row, col = positions[idx]
            fig.add_trace(
                go.Heatmap(z=cm, colorscale='Blues', showscale=False),
                row=row, col=col
            )
        
        fig.update_layout(height=800, title_text="Confusion Matrices for All Models")
        fig.write_html('screenshots/confusion_matrices.html')
        print("  ✓ Saved: screenshots/confusion_matrices.html")
        
        # 3. Best Model Identification
        best_model_name = max(self.results, key=lambda x: self.results[x]['accuracy'])
        best_accuracy = self.results[best_model_name]['accuracy']
        
        print(f"\n✓ Best Model: {best_model_name} (Accuracy: {best_accuracy:.4f})")
        
        return best_model_name
    
    def save_models(self):
        """Save trained models and artifacts"""
        print("\n" + "=" * 80)
        print("SAVING MODELS")
        print("=" * 80)
        
        # Save each model
        for name, model in self.models.items():
            filename = f"saved_models/{name.replace(' ', '_').lower()}_model.pkl"
            joblib.dump(model, filename)
            print(f"  ✓ Saved: {filename}")
        
        # Save scaler
        joblib.dump(self.scaler, 'saved_models/scaler.pkl')
        print(f"  ✓ Saved: saved_models/scaler.pkl")
        
        # Save label encoders
        joblib.dump(self.label_encoders, 'saved_models/label_encoders.pkl')
        print(f"  ✓ Saved: saved_models/label_encoders.pkl")
        
        # Save results
        with open('saved_models/model_results.json', 'w') as f:
            json.dump(self.results, f, indent=4)
        print(f"  ✓ Saved: saved_models/model_results.json")
        
        # Save feature names
        feature_columns = ['Views', 'Likes', 'Shares', 'Comments',
                          'total_engagement', 'engagement_rate', 'engagement_score',
                          'view_to_like_ratio', 'comment_to_like_ratio', 'share_to_like_ratio',
                          'likes_per_view', 'comments_per_view', 'shares_per_view']
        
        if 'Platform' in self.df_processed.columns:
            feature_columns.append('Platform_encoded')
        if 'Content_Type' in self.df_processed.columns:
            feature_columns.append('Content_Type_encoded')
        if 'Region' in self.df_processed.columns:
            feature_columns.append('Region_encoded')
        if 'Hashtag' in self.df_processed.columns:
            feature_columns.append('Hashtag_encoded')
        
        with open('saved_models/feature_names.json', 'w') as f:
            json.dump(feature_columns, f, indent=4)
        print(f"  ✓ Saved: saved_models/feature_names.json")
        
        print("\n✓ All models and artifacts saved successfully!")
    
    def run_complete_pipeline(self):
        """Run the complete training pipeline"""
        print("\n" + "=" * 80)
        print("VIRALYZE AI - COMPLETE TRAINING PIPELINE")
        print("=" * 80)
        
        # Step 1: Load Data
        self.load_data()
        
        # Step 2: Explore Data
        self.explore_data()
        
        # Step 3: Preprocess Data
        self.preprocess_data()
        
        # Step 4: Perform EDA
        self.perform_eda()
        
        # Step 5: Prepare Features
        self.prepare_features()
        
        # Step 6: Train Models
        self.train_models()
        
        # Step 7: Evaluate Models
        best_model = self.evaluate_models()
        
        # Step 8: Save Models
        self.save_models()
        
        print("\n" + "=" * 80)
        print("TRAINING COMPLETE!")
        print("=" * 80)
        print(f"\n✓ Best Model: {best_model}")
        print(f"✓ All models saved to: saved_models/")
        print(f"✓ All visualizations saved to: screenshots/")
        print("\nNext step: Run the Streamlit app with 'streamlit run app.py'")
        print("=" * 80)


if __name__ == "__main__":
    # Initialize and run the pipeline
    viralyze = ViralyzeAI()
    viralyze.run_complete_pipeline()

# Made with Bob
