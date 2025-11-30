#!/usr/bin/env python3
"""
Thai Jazz Music Analysis - Machine Learning Analysis Page
Advanced ML models for musical classification and pattern recognition
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
import joblib
import json

def show_ml_analysis():
    """Main function to display ML analysis page"""
    
    st.set_page_config(
        page_title="Thai Jazz ML Analysis",
        page_icon="🤖",
        layout="wide"
    )
    
    st.markdown("# 🤖 Machine Learning Analysis")
    st.markdown("*Advanced machine learning models for Thai Jazz musical classification and pattern recognition*")
    
    # Load data
    dataset = load_data()
    ml_features = load_ml_features()
    
    if dataset.empty:
        st.warning("Dataset not found. Creating sample data for demonstration.")
        dataset = create_sample_data()
    
    if ml_features.empty:
        ml_features = create_ml_features(dataset)
    
    # Sidebar configuration
    with st.sidebar:
        st.markdown("### ⚙️ ML Configuration")
        
        # Model selection
        model_type = st.selectbox(
            "Select Model Type:",
            ["Classification", "Clustering", "Dimensionality Reduction", "Ensemble"]
        )
        
        # Target variable
        target_options = ['technique', 'cultural_origin', 'complexity']
        target_variable = st.selectbox(
            "Target Variable:",
            target_options,
            index=0
        )
        
        # Feature selection
        if not ml_features.empty:
            feature_selection = st.multiselect(
                "Select Features (leave empty for all):",
                ml_features.columns.tolist(),
                default=[]
            )
        else:
            feature_selection = []
        
        # Model parameters
        st.markdown("---")
        st.markdown("#### 🎯 Model Parameters")
        
        if model_type == "Classification":
            classifier = st.selectbox(
                "Classifier:",
                ["Random Forest", "Gradient Boosting", "Logistic Regression", "SVM"]
            )
            test_size = st.slider("Test Size:", 0.1, 0.4, 0.2, 0.05)
            cross_val = st.checkbox("Cross Validation", value=True)
            
        elif model_type == "Clustering":
            n_clusters = st.slider("Number of Clusters:", 2, 10, 4)
            clustering_algo = st.selectbox("Clustering Algorithm:", ["K-Means", "DBSCAN"])
            
        elif model_type == "Dimensionality Reduction":
            n_components = st.slider("Number of Components:", 2, min(10, len(ml_features.columns) if not ml_features.empty else 5), 3)
            reduction_method = st.selectbox("Reduction Method:", ["PCA", "t-SNE"])
    
    # Main content based on model type
    if model_type == "Classification":
        run_classification_analysis(dataset, ml_features, target_variable, classifier, test_size, cross_val, feature_selection)
    elif model_type == "Clustering":
        run_clustering_analysis(ml_features, n_clusters, clustering_algo, feature_selection)
    elif model_type == "Dimensionality Reduction":
        run_dimensionality_reduction(ml_features, n_components, reduction_method, target_variable, feature_selection)
    elif model_type == "Ensemble":
        run_ensemble_analysis(dataset, ml_features, target_variable, feature_selection)

def load_data():
    """Load the main dataset"""
    try:
        return pd.read_csv('thai_jazz_dataset.csv')
    except FileNotFoundError:
        return pd.DataFrame()

def load_ml_features():
    """Load ML features dataset"""
    try:
        return pd.read_csv('thai_jazz_ml_features.csv')
    except FileNotFoundError:
        return pd.DataFrame()

def create_sample_data():
    """Create sample data for demonstration"""
    np.random.seed(42)
    
    techniques = [
        'Hybridization', 'Modal Jazz', 'Traditional Thai', 'Call and Response', 
        'Improvisation', 'Polyrhythm', 'Khaen Integration', 'Saw Duang Fusion',
        'Jazz Harmony', 'Thai Pentatonic', 'Swing Rhythm', 'Luk Thung Jazz'
    ]
    
    cultural_origins = [
        'Thai-Jazz Fusion', 'Traditional Thai', 'Contemporary Jazz', 'Luk Thung Jazz',
        'Isan Jazz', 'Bangkok Jazz Scene', 'Northern Thai Jazz', 'Southern Thai Fusion'
    ]
    
    complexities = ['Simple', 'Medium', 'Complex', 'Advanced']
    
    n_samples = 200
    
    data = {
        'title': [f'Thai Jazz Piece {i+1}' for i in range(n_samples)],
        'technique': np.random.choice(techniques, n_samples),
        'cultural_origin': np.random.choice(cultural_origins, n_samples),
        'complexity': np.random.choice(complexities, n_samples),
        'year': np.random.randint(1980, 2024, n_samples),
        'duration_minutes': np.random.uniform(3, 12, n_samples),
        'tempo_bpm': np.random.randint(60, 180, n_samples),
        'key_signature': np.random.choice(['C', 'D', 'E', 'F', 'G', 'A', 'B'], n_samples),
        'time_signature': np.random.choice(['4/4', '3/4', '6/8', '5/4'], n_samples),
        'instrumentation_score': np.random.uniform(0, 10, n_samples),
        'fusion_complexity': np.random.uniform(1, 5, n_samples)
    }
    
    return pd.DataFrame(data)

def create_ml_features(dataset):
    """Create ML features from dataset"""
    if dataset.empty:
        return pd.DataFrame()
    
    # Create numerical features
    features = dataset.copy()
    
    # Encode categorical variables
    le_technique = LabelEncoder()
    le_origin = LabelEncoder()
    le_complexity = LabelEncoder()
    le_key = LabelEncoder()
    le_time = LabelEncoder()
    
    if 'technique' in features.columns:
        features['technique_encoded'] = le_technique.fit_transform(features['technique'])
    if 'cultural_origin' in features.columns:
        features['cultural_origin_encoded'] = le_origin.fit_transform(features['cultural_origin'])
    if 'complexity' in features.columns:
        features['complexity_encoded'] = le_complexity.fit_transform(features['complexity'])
    if 'key_signature' in features.columns:
        features['key_encoded'] = le_key.fit_transform(features['key_signature'])
    if 'time_signature' in features.columns:
        features['time_encoded'] = le_time.fit_transform(features['time_signature'])
    
    # Create additional features
    features['year_normalized'] = (features['year'] - features['year'].min()) / (features['year'].max() - features['year'].min())
    features['duration_normalized'] = (features['duration_minutes'] - features['duration_minutes'].min()) / (features['duration_minutes'].max() - features['duration_minutes'].min())
    features['tempo_normalized'] = (features['tempo_bpm'] - features['tempo_bpm'].min()) / (features['tempo_bpm'].max() - features['tempo_bpm'].min())
    
    # Select feature columns
    feature_cols = [col for col in features.columns if col.endswith('_encoded') or col.endswith('_normalized') or col in ['instrumentation_score', 'fusion_complexity']]
    
    return features[feature_cols]

def run_classification_analysis(dataset, ml_features, target_variable, classifier, test_size, cross_val, feature_selection):
    """Run classification analysis"""
    
    st.markdown(f"### 📊 Classification Analysis: {classifier}")
    
    # Prepare data
    if ml_features.empty:
        # Use dataset directly if no ML features available
        X, y, feature_names = prepare_features_from_dataset(dataset, target_variable)
    else:
        X, y, feature_names = prepare_features_from_ml_data(ml_features, dataset, target_variable, feature_selection)
    
    if X is None or y is None:
        st.error("Unable to prepare features for classification")
        return
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42, stratify=y)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    with st.spinner(f"Training {classifier} model..."):
        model = get_classifier(classifier)
        
        if classifier == "Logistic Regression":
            model.fit(X_train_scaled, y_train)
            y_pred = model.predict(X_test_scaled)
        else:
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
    
    # Display results
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 📈 Model Performance")
        accuracy = accuracy_score(y_test, y_pred)
        st.metric("Accuracy", f"{accuracy:.3f}")
        
        if cross_val:
            cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
            st.metric("Cross-Val Score", f"{cv_scores.mean():.3f} (±{cv_scores.std():.3f})")
    
    with col2:
        st.markdown("#### 🎯 Classification Report")
        report = classification_report(y_test, y_pred, output_dict=True)
        st.json(report)
    
    # Confusion matrix
    st.markdown("#### 🔍 Confusion Matrix")
    cm = confusion_matrix(y_test, y_pred)
    
    fig = px.imshow(
        cm,
        labels=dict(x="Predicted", y="Actual", color="Count"),
        x=sorted(set(y_test)),
        y=sorted(set(y_test)),
        color_continuous_scale="Blues",
        title=f"Confusion Matrix - {classifier}"
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)
    
    # Feature importance (if available)
    if hasattr(model, 'feature_importances_'):
        st.markdown("#### 🌟 Feature Importance")
        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        fig = px.bar(
            importance_df.head(15),
            x='importance',
            y='feature',
            orientation='h',
            title="Top 15 Most Important Features",
            color='importance',
            color_continuous_scale='viridis'
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Model download
    if st.button("💾 Save Model"):
        model_data = {
            'model': model,
            'scaler': scaler if classifier == "Logistic Regression" else None,
            'feature_names': feature_names,
            'target_variable': target_variable,
            'accuracy': accuracy
        }
        joblib.dump(model_data, f'{classifier.lower().replace(" ", "_")}_model.pkl')
        st.success(f"Model saved as {classifier.lower().replace(' ', '_')}_model.pkl")

def run_clustering_analysis(ml_features, n_clusters, clustering_algo, feature_selection):
    """Run clustering analysis"""
    
    st.markdown(f"### 🎯 Clustering Analysis: {clustering_algo}")
    
    # Prepare features
    if ml_features.empty:
        st.error("No ML features available for clustering")
        return
    
    if feature_selection:
        X = ml_features[feature_selection]
    else:
        X = ml_features
    
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Perform clustering
    with st.spinner(f"Performing {clustering_algo} clustering..."):
        if clustering_algo == "K-Means":
            clusterer = KMeans(n_clusters=n_clusters, random_state=42)
            clusters = clusterer.fit_predict(X_scaled)
        else:
            st.warning("DBSCAN not implemented yet, using K-Means instead")
            clusterer = KMeans(n_clusters=n_clusters, random_state=42)
            clusters = clusterer.fit_predict(X_scaled)
    
    # Display results
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 📊 Cluster Statistics")
        cluster_counts = pd.Series(clusters).value_counts().sort_index()
        for cluster, count in cluster_counts.items():
            st.metric(f"Cluster {cluster}", f"{count} samples")
    
    with col2:
        st.markdown("#### 🎯 Cluster Centers")
        if hasattr(clusterer, 'cluster_centers_'):
            centers_df = pd.DataFrame(
                clusterer.cluster_centers_,
                columns=[f"Feature_{i}" for i in range(clusterer.cluster_centers_.shape[1])]
            )
            st.dataframe(centers_df)
    
    # Visualize clusters using PCA
    if X_scaled.shape[1] > 2:
        pca = PCA(n_components=2)
        X_pca = pca.fit_transform(X_scaled)
    else:
        X_pca = X_scaled
    
    fig = px.scatter(
        x=X_pca[:, 0],
        y=X_pca[:, 1],
        color=clusters.astype(str),
        title=f"{clustering_algo} Clustering Visualization (PCA)",
        labels={'x': 'First Principal Component', 'y': 'Second Principal Component'},
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)
    
    # Cluster characteristics
    st.markdown("#### 🌟 Cluster Characteristics")
    
    cluster_data = X.copy()
    cluster_data['cluster'] = clusters
    
    # Show average feature values per cluster
    cluster_means = cluster_data.groupby('cluster').mean()
    
    fig = px.imshow(
        cluster_means.T,
        title="Average Feature Values by Cluster",
        color_continuous_scale='viridis',
        aspect='auto'
    )
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)

def run_dimensionality_reduction(ml_features, n_components, reduction_method, target_variable, feature_selection):
    """Run dimensionality reduction analysis"""
    
    st.markdown(f"### 📉 Dimensionality Reduction: {reduction_method}")
    
    # Prepare features
    if ml_features.empty:
        st.error("No ML features available for dimensionality reduction")
        return
    
    if feature_selection:
        X = ml_features[feature_selection]
    else:
        X = ml_features
    
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Perform dimensionality reduction
    with st.spinner(f"Performing {reduction_method}..."):
        if reduction_method == "PCA":
            reducer = PCA(n_components=n_components)
            X_reduced = reducer.fit_transform(X_scaled)
            explained_variance = reducer.explained_variance_ratio_
        else:
            st.warning("t-SNE not implemented yet, using PCA instead")
            reducer = PCA(n_components=n_components)
            X_reduced = reducer.fit_transform(X_scaled)
            explained_variance = reducer.explained_variance_ratio_
    
    # Display results
    st.markdown(f"#### 📊 {reduction_method} Results")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🎯 Explained Variance")
        for i, var in enumerate(explained_variance):
            st.metric(f"Component {i+1}", f"{var:.3f} ({var*100:.1f}%)")
        
        total_variance = sum(explained_variance)
        st.metric("Total Variance", f"{total_variance:.3f} ({total_variance*100:.1f}%)")
    
    with col2:
        st.markdown("#### 📈 Cumulative Variance")
        cumulative_variance = np.cumsum(explained_variance)
        
        fig = px.line(
            x=range(1, len(cumulative_variance) + 1),
            y=cumulative_variance,
            title="Cumulative Explained Variance",
            labels={'x': 'Component', 'y': 'Cumulative Variance'},
            markers=True
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    # 2D visualization (if possible)
    if n_components >= 2:
        fig = px.scatter(
            x=X_reduced[:, 0],
            y=X_reduced[:, 1],
            title=f"{reduction_method} 2D Visualization",
            labels={'x': f'{reduction_method}1', 'y': f'{reduction_method}2'},
            color_discrete_sequence=['#1f77b4']
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Feature loadings (for PCA)
    if reduction_method == "PCA" and hasattr(reducer, 'components_'):
        st.markdown("#### 🌟 Feature Loadings")
        
        loadings_df = pd.DataFrame(
            reducer.components_.T,
            columns=[f'PC{i+1}' for i in range(len(reducer.components_))],
            index=X.columns if hasattr(X, 'columns') else [f'Feature_{i}' for i in range(X.shape[1])]
        )
        
        fig = px.imshow(
            loadings_df,
            title="Feature Loadings on Principal Components",
            color_continuous_scale='RdBu_r',
            aspect='auto'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

def run_ensemble_analysis(dataset, ml_features, target_variable, feature_selection):
    """Run ensemble analysis"""
    
    st.markdown("### 🎭 Ensemble Analysis")
    
    # Prepare data
    if ml_features.empty:
        X, y, feature_names = prepare_features_from_dataset(dataset, target_variable)
    else:
        X, y, feature_names = prepare_features_from_ml_data(ml_features, dataset, target_variable, feature_selection)
    
    if X is None or y is None:
        st.error("Unable to prepare features for ensemble analysis")
        return
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train multiple models
    models = {
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'Gradient Boosting': GradientBoostingClassifier(n_estimators=100, random_state=42),
        'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
        'SVM': SVC(probability=True, random_state=42)
    }
    
    results = {}
    predictions = {}
    
    with st.spinner("Training ensemble models..."):
        for name, model in models.items():
            if name == 'Logistic Regression':
                model.fit(X_train_scaled, y_train)
                pred = model.predict(X_test_scaled)
                pred_proba = model.predict_proba(X_test_scaled)
            else:
                model.fit(X_train, y_train)
                pred = model.predict(X_test)
                pred_proba = model.predict_proba(X_test) if hasattr(model, 'predict_proba') else None
            
            accuracy = accuracy_score(y_test, pred)
            results[name] = accuracy
            predictions[name] = {'pred': pred, 'proba': pred_proba}
    
    # Display results
    st.markdown("#### 📊 Individual Model Results")
    
    results_df = pd.DataFrame(list(results.items()), columns=['Model', 'Accuracy'])
    results_df = results_df.sort_values('Accuracy', ascending=False)
    
    fig = px.bar(
        results_df,
        x='Accuracy',
        y='Model',
        orientation='h',
        title="Individual Model Accuracies",
        color='Accuracy',
        color_continuous_scale='viridis'
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Ensemble prediction (majority voting)
    ensemble_preds = []
    for i in range(len(y_test)):
        votes = [predictions[name]['pred'][i] for name in models.keys()]
        ensemble_pred = max(set(votes), key=votes.count)
        ensemble_preds.append(ensemble_pred)
    
    ensemble_accuracy = accuracy_score(y_test, ensemble_preds)
    
    st.markdown("#### 🎭 Ensemble Results")
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Best Individual Model", f"{max(results.values()):.3f}")
        st.metric("Ensemble Accuracy", f"{ensemble_accuracy:.3f}")
    
    with col2:
        improvement = ensemble_accuracy - max(results.values())
        st.metric("Ensemble Improvement", f"{improvement:.3f}")
        st.metric("Models in Ensemble", len(models))

def prepare_features_from_dataset(dataset, target_variable):
    """Prepare features from main dataset"""
    if dataset.empty or target_variable not in dataset.columns:
        return None, None, []
    
    # Separate features and target
    feature_cols = [col for col in dataset.columns if col != target_variable and dataset[col].dtype in ['int64', 'float64']]
    
    if not feature_cols:
        # If no numerical features, create encoded features
        categorical_cols = [col for col in dataset.columns if col != target_variable and dataset[col].dtype == 'object']
        
        X = pd.DataFrame()
        feature_names = []
        
        for col in categorical_cols:
            le = LabelEncoder()
            X[f'{col}_encoded'] = le.fit_transform(dataset[col])
            feature_names.append(f'{col}_encoded')
    else:
        X = dataset[feature_cols]
        feature_names = feature_cols
    
    y = dataset[target_variable]
    
    # Encode target if categorical
    if y.dtype == 'object':
        le_target = LabelEncoder()
        y = le_target.fit_transform(y)
    
    return X, y, feature_names

def prepare_features_from_ml_data(ml_features, dataset, target_variable, feature_selection):
    """Prepare features from ML features dataset"""
    if ml_features.empty:
        return prepare_features_from_dataset(dataset, target_variable)
    
    if feature_selection:
        X = ml_features[feature_selection]
    else:
        X = ml_features
    
    feature_names = X.columns.tolist()
    
    # Get target from dataset
    if target_variable in dataset.columns:
        y = dataset[target_variable]
        
        # Encode target if categorical
        if y.dtype == 'object':
            le_target = LabelEncoder()
            y = le_target.fit_transform(y)
    else:
        return None, None, []
    
    return X, y, feature_names

def get_classifier(classifier_name):
    """Get classifier based on name"""
    classifiers = {
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'Gradient Boosting': GradientBoostingClassifier(n_estimators=100, random_state=42),
        'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
        'SVM': SVC(random_state=42)
    }
    return classifiers.get(classifier_name, RandomForestClassifier(n_estimators=100, random_state=42))

if __name__ == "__main__":
    show_ml_analysis()