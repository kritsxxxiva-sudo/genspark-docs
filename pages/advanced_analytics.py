#!/usr/bin/env python3
"""
Thai Jazz Music Analysis - Advanced Analytics Page
Sophisticated statistical analysis, pattern discovery, and deep insights
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from scipy import stats
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
from sklearn.cluster import DBSCAN
import networkx as nx

def show_advanced_analytics():
    """Main function to display advanced analytics page"""
    
    st.set_page_config(
        page_title="Thai Jazz Advanced Analytics",
        page_icon="🔬",
        layout="wide"
    )
    
    st.markdown("# 🔬 Advanced Analytics")
    st.markdown("*Sophisticated statistical analysis, pattern discovery, and deep insights into Thai Jazz music*")
    
    # Load data
    dataset = load_data()
    musical_analysis = load_musical_analysis()
    
    if dataset.empty:
        st.warning("Dataset not found. Creating sample data for demonstration.")
        dataset = create_sample_data()
    
    # Sidebar configuration
    with st.sidebar:
        st.markdown("### ⚙️ Analytics Configuration")
        
        # Analysis type
        analysis_type = st.radio(
            "Analysis Type:",
            ["📊 Statistical Analysis", "🔍 Pattern Discovery", "🔗 Network Analysis", "🧠 Deep Insights", "📈 Predictive Analytics"]
        )
        
        # Advanced options
        with st.expander("🔧 Advanced Options"):
            confidence_level = st.slider("Confidence Level:", 0.8, 0.99, 0.95, 0.01)
            outlier_detection = st.checkbox("Outlier Detection", value=True)
            normalize_data = st.checkbox("Normalize Data", value=True)
        
        # Filter options
        st.markdown("---")
        if 'technique' in dataset.columns:
            techniques = dataset['technique'].unique()
            selected_techniques = st.multiselect(
                "Filter Techniques:",
                techniques,
                default=techniques[:5] if len(techniques) > 5 else techniques
            )
        else:
            selected_techniques = []
    
    # Filter data
    filtered_data = filter_data(dataset, selected_techniques)
    
    # Route to appropriate analysis
    if analysis_type == "📊 Statistical Analysis":
        run_statistical_analysis(filtered_data, confidence_level, outlier_detection, normalize_data)
    elif analysis_type == "🔍 Pattern Discovery":
        run_pattern_discovery(filtered_data, outlier_detection)
    elif analysis_type == "🔗 Network Analysis":
        run_network_analysis(filtered_data, musical_analysis)
    elif analysis_type == "🧠 Deep Insights":
        run_deep_insights(filtered_data, musical_analysis)
    elif analysis_type == "📈 Predictive Analytics":
        run_predictive_analytics(filtered_data)

def load_data():
    """Load the main dataset"""
    try:
        return pd.read_csv('thai_jazz_dataset.csv')
    except FileNotFoundError:
        return pd.DataFrame()

def load_musical_analysis():
    """Load musical analysis data"""
    try:
        with open('musical_analysis.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"techniques": [], "instruments": [], "analysis": {}}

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
    
    n_samples = 300
    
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
        'fusion_complexity': np.random.uniform(1, 5, n_samples),
        'harmonic_complexity': np.random.uniform(1, 10, n_samples),
        'rhythmic_complexity': np.random.uniform(1, 10, n_samples),
        'cultural_authenticity': np.random.uniform(0, 1, n_samples),
        'innovation_score': np.random.uniform(0, 1, n_samples)
    }
    
    return pd.DataFrame(data)

def filter_data(dataset, techniques):
    """Filter dataset based on selections"""
    filtered = dataset.copy()
    
    if techniques:
        filtered = filtered[filtered['technique'].isin(techniques)]
    
    return filtered

def run_statistical_analysis(data, confidence_level, outlier_detection, normalize_data):
    """Run sophisticated statistical analysis"""
    
    st.markdown("### 📊 Advanced Statistical Analysis")
    
    # Numerical columns
    numerical_cols = data.select_dtypes(include=[np.number]).columns.tolist()
    
    if not numerical_cols:
        st.warning("No numerical columns available for statistical analysis")
        return
    
    # Descriptive statistics
    with st.expander("📋 Descriptive Statistics", expanded=True):
        st.markdown("#### 📈 Summary Statistics")
        
        desc_stats = data[numerical_cols].describe()
        
        # Add confidence intervals
        for col in numerical_cols:
            mean_val = data[col].mean()
            std_val = data[col].std()
            n = len(data[col].dropna())
            
            if n > 1:
                margin_error = stats.t.ppf((1 + confidence_level) / 2, n - 1) * (std_val / np.sqrt(n))
                desc_stats.loc[f'{col}_ci_lower'] = mean_val - margin_error
                desc_stats.loc[f'{col}_ci_upper'] = mean_val + margin_error
        
        st.dataframe(desc_stats.round(3))
    
    # Hypothesis testing
    with st.expander("🧪 Hypothesis Testing"):
        st.markdown("#### 🎯 Statistical Tests")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Normality tests
            st.markdown("**Normality Tests (Shapiro-Wilk)**")
            normality_results = {}
            for col in numerical_cols[:5]:  # Test first 5 columns
                try:
                    stat, p_value = stats.shapiro(data[col].dropna()[:100])  # Limit sample size
                    normality_results[col] = {'statistic': stat, 'p_value': p_value, 'normal': p_value > 0.05}
                except:
                    normality_results[col] = {'statistic': None, 'p_value': None, 'normal': False}
            
            normality_df = pd.DataFrame(normality_results).T
            st.dataframe(normality_df)
        
        with col2:
            # Correlation tests
            st.markdown("**Correlation Tests**")
            if len(numerical_cols) >= 2:
                col_a = st.selectbox("Variable A:", numerical_cols)
                col_b = st.selectbox("Variable B:", [c for c in numerical_cols if c != col_a])
                
                corr_coef, p_value = stats.pearsonr(data[col_a].dropna(), data[col_b].dropna())
                
                st.metric("Pearson Correlation", f"{corr_coef:.3f}")
                st.metric("P-value", f"{p_value:.3f}")
                st.metric("Significant", "Yes" if p_value < (1 - confidence_level) else "No")
    
    # Outlier detection
    if outlier_detection:
        with st.expander("🔍 Outlier Detection"):
            st.markdown("#### 🚨 Advanced Outlier Detection")
            
            selected_col = st.selectbox("Select variable for outlier detection:", numerical_cols)
            
            # Multiple outlier detection methods
            methods = ['IQR Method', 'Z-Score Method', 'Isolation Forest', 'DBSCAN']
            selected_method = st.selectbox("Outlier detection method:", methods)
            
            outliers = detect_outliers(data[selected_col], selected_method)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.metric("Total Samples", len(data))
                st.metric("Outliers Detected", len(outliers))
                st.metric("Outlier Percentage", f"{len(outliers)/len(data)*100:.1f}%")
            
            with col2:
                # Visualize outliers
                fig = go.Figure()
                
                # Normal points
                normal_mask = ~data.index.isin(outliers)
                fig.add_trace(go.Scatter(
                    x=data[normal_mask].index,
                    y=data[normal_mask][selected_col],
                    mode='markers',
                    name='Normal',
                    marker=dict(color='blue', size=5)
                ))
                
                # Outliers
                if len(outliers) > 0:
                    fig.add_trace(go.Scatter(
                        x=outliers,
                        y=data.loc[outliers, selected_col],
                        mode='markers',
                        name='Outliers',
                        marker=dict(color='red', size=8, symbol='x')
                    ))
                
                fig.update_layout(
                    title=f"Outlier Detection using {selected_method}",
                    xaxis_title="Sample Index",
                    yaxis_title=selected_col,
                    height=400
                )
                
                st.plotly_chart(fig, use_container_width=True)
    
    # Advanced distributions
    with st.expander("📊 Distribution Analysis"):
        st.markdown("#### 📋 Advanced Distribution Analysis")
        
        selected_var = st.selectbox("Select variable for distribution analysis:", numerical_cols)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Distribution plot with multiple overlays
            fig = go.Figure()
            
            # Histogram
            fig.add_trace(go.Histogram(
                x=data[selected_var],
                name='Histogram',
                nbinsx=30,
                opacity=0.7
            ))
            
            # Normal distribution overlay
            mean_val = data[selected_var].mean()
            std_val = data[selected_var].std()
            x_norm = np.linspace(data[selected_var].min(), data[selected_var].max(), 100)
            y_norm = stats.norm.pdf(x_norm, mean_val, std_val) * len(data) * (data[selected_var].max() - data[selected_var].min()) / 30
            
            fig.add_trace(go.Scatter(
                x=x_norm,
                y=y_norm,
                mode='lines',
                name='Normal Distribution',
                line=dict(color='red', width=2)
            ))
            
            fig.update_layout(
                title=f"Distribution of {selected_var}",
                xaxis_title=selected_var,
                yaxis_title="Frequency",
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Q-Q plot
            fig = go.Figure()
            
            # Calculate theoretical quantiles
            sorted_data = np.sort(data[selected_var].dropna())
            theoretical_quantiles = stats.norm.ppf(np.linspace(0.01, 0.99, len(sorted_data)))
            
            # Q-Q plot
            fig.add_trace(go.Scatter(
                x=theoretical_quantiles,
                y=sorted_data,
                mode='markers',
                name='Data Quantiles',
                marker=dict(size=4)
            ))
            
            # Reference line
            z_scores = theoretical_quantiles
            reference_line = mean_val + std_val * z_scores
            
            fig.add_trace(go.Scatter(
                x=theoretical_quantiles,
                y=reference_line,
                mode='lines',
                name='Reference Line',
                line=dict(color='red', width=2)
            ))
            
            fig.update_layout(
                title=f"Q-Q Plot for {selected_var}",
                xaxis_title="Theoretical Quantiles",
                yaxis_title="Sample Quantiles",
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)

def run_pattern_discovery(data, outlier_detection):
    """Run advanced pattern discovery"""
    
    st.markdown("### 🔍 Advanced Pattern Discovery")
    
    numerical_cols = data.select_dtypes(include=[np.number]).columns.tolist()
    
    if not numerical_cols:
        st.warning("No numerical columns available for pattern discovery")
        return
    
    # Data preprocessing
    if outlier_detection:
        # Remove outliers for cleaner pattern discovery
        clean_data = remove_outliers_advanced(data[numerical_cols])
    else:
        clean_data = data[numerical_cols]
    
    # Pattern discovery algorithms
    st.markdown("#### 🧠 Pattern Discovery Algorithms")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Clustering patterns
        st.markdown("**🎯 Clustering Patterns**")
        
        n_clusters = st.slider("Number of clusters:", 2, 8, 4)
        clustering_method = st.selectbox("Clustering method:", ["K-Means", "DBSCAN", "Hierarchical"])
        
        clusters = perform_clustering(clean_data, n_clusters, clustering_method)
        
        if clusters is not None:
            # Visualize clusters using PCA
            if clean_data.shape[1] > 2:
                pca = PCA(n_components=2)
                pca_data = pca.fit_transform(StandardScaler().fit_transform(clean_data))
            else:
                pca_data = StandardScaler().fit_transform(clean_data)
            
            fig = px.scatter(
                x=pca_data[:, 0],
                y=pca_data[:, 1],
                color=clusters.astype(str),
                title=f"Pattern Clusters using {clustering_method}",
                labels={'x': 'First Component', 'y': 'Second Component'},
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)
            
            # Cluster characteristics
            cluster_df = clean_data.copy()
            cluster_df['cluster'] = clusters
            cluster_means = cluster_df.groupby('cluster').mean()
            
            st.write("**Cluster Characteristics:**")
            st.dataframe(cluster_means.round(3))
    
    with col2:
        # Association patterns
        st.markdown("**🔗 Association Patterns**")
        
        if len(numerical_cols) >= 2:
            # Find strong correlations
            corr_matrix = clean_data.corr()
            strong_correlations = []
            
            for i in range(len(numerical_cols)):
                for j in range(i+1, len(numerical_cols)):
                    corr_val = corr_matrix.iloc[i, j]
                    if abs(corr_val) > 0.7:  # Strong correlation threshold
                        strong_correlations.append({
                            'Variable 1': numerical_cols[i],
                            'Variable 2': numerical_cols[j],
                            'Correlation': corr_val
                        })
            
            if strong_correlations:
                corr_df = pd.DataFrame(strong_correlations).sort_values('Correlation', key=abs, ascending=False)
                st.write("**Strong Correlations Found:**")
                st.dataframe(corr_df.round(3))
            else:
                st.info("No strong correlations found (>0.7)")
    
    # Temporal patterns
    if 'year' in data.columns:
        with st.expander("📅 Temporal Pattern Discovery"):
            st.markdown("#### ⏰ Temporal Patterns")
            
            # Time series analysis
            temporal_data = data.groupby('year')[numerical_cols].mean().reset_index()
            
            # Find trends
            trend_analysis = {}
            for col in numerical_cols:
                if len(temporal_data) >= 3:
                    slope, intercept, r_value, p_value, std_err = stats.linregress(temporal_data['year'], temporal_data[col])
                    trend_analysis[col] = {
                        'slope': slope,
                        'r_squared': r_value**2,
                        'p_value': p_value,
                        'trend': 'Increasing' if slope > 0 else 'Decreasing'
                    }
            
            if trend_analysis:
                trend_df = pd.DataFrame(trend_analysis).T
                st.write("**Temporal Trends:**")
                st.dataframe(trend_df.round(4))
            
            # Visualize temporal patterns
            fig = go.Figure()
            
            for col in numerical_cols[:3]:  # Show first 3 variables
                fig.add_trace(go.Scatter(
                    x=temporal_data['year'],
                    y=temporal_data[col],
                    mode='lines+markers',
                    name=col,
                    line=dict(width=2)
                ))
            
            fig.update_layout(
                title="Temporal Patterns in Thai Jazz",
                xaxis_title="Year",
                yaxis_title="Normalized Value",
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
    
    # Anomaly detection
    with st.expander("🚨 Advanced Anomaly Detection"):
        st.markdown("#### 🔎 Sophisticated Anomaly Detection")
        
        anomaly_method = st.selectbox("Anomaly detection method:", ["Isolation Forest", "DBSCAN", "Statistical Outliers"])
        contamination = st.slider("Contamination rate:", 0.01, 0.2, 0.05, 0.01)
        
        anomalies = detect_anomalies_advanced(clean_data, anomaly_method, contamination)
        
      if anomalies is not None:
            st.metric("Anomalies Detected", len(anomalies))
            st.metric("Anomaly Percentage", f"{len(anomalies)/len(clean_data)*100:.1f}%")
            
            if len(anomalies) > 0:
                st.write("**Anomalous Samples:**")
                anomaly_data = clean_data.iloc[anomalies]
                st.dataframe(anomaly_data.round(3))

def run_network_analysis(data, musical_analysis):
    """Run network analysis for relationship discovery"""
    
    st.markdown("### 🔗 Network Analysis")
    
    # Create networks based on different relationships
    st.markdown("#### 🕸️ Relationship Networks")
    
    # Technique-Cultural Origin network
    if 'technique' in data.columns and 'cultural_origin' in data.columns:
        with st.expander("🎵 Technique-Cultural Network"):
            st.markdown("**Technique-Cultural Origin Relationships**")
            
            # Create bipartite network
            technique_origin_edges = []
            technique_counts = data.groupby(['technique', 'cultural_origin']).size().reset_index(name='weight')
            
            for _, row in technique_counts.iterrows():
                technique_origin_edges.append((row['technique'], row['cultural_origin'], row['weight']))
            
            # Create network visualization
            G = nx.Graph()
            for edge in technique_origin_edges:
                G.add_edge(edge[0], edge[1], weight=edge[2])
            
            # Calculate network metrics
            if len(G.nodes()) > 0:
                st.metric("Network Nodes", G.number_of_nodes())
                st.metric("Network Edges", G.number_of_edges())
                st.metric("Network Density", f"{nx.density(G):.3f}")
                
                # Degree centrality
                degree_centrality = nx.degree_centrality(G)
                centrality_df = pd.DataFrame(list(degree_centrality.items()), columns=['Node', 'Centrality'])
                centrality_df = centrality_df.sort_values('Centrality', ascending=False)
                
                st.write("**Top Nodes by Centrality:**")
                st.dataframe(centrality_df.head(10))
                
                # Visualize network (simplified)
                if len(G.nodes()) <= 20:
                    fig = visualize_network_simple(G, "Technique-Cultural Network")
                    st.plotly_chart(fig, use_container_width=True)
    
    # Technique similarity network
    if 'technique' in data.columns:
        with st.expander("🎯 Technique Similarity Network"):
            st.markdown("**Technique Similarity Based on Co-occurrence**")
            
            # Create technique co-occurrence matrix
            if 'cultural_origin' in data.columns:
                technique_crosstab = pd.crosstab(data['technique'], data['cultural_origin'])
                technique_similarity = np.corrcoef(technique_crosstab.values)
                
                # Create similarity network
                technique_names = technique_crosstab.index.tolist()
                similarity_edges = []
                
                for i in range(len(technique_names)):
                    for j in range(i+1, len(technique_names)):
                        similarity = technique_similarity[i, j]
                        if similarity > 0.3:  # Threshold for similarity
                            similarity_edges.append((technique_names[i], technique_names[j], similarity))
                
                if similarity_edges:
                    G_similarity = nx.Graph()
                    for edge in similarity_edges:
                        G_similarity.add_edge(edge[0], edge[1], weight=edge[2])
                    
                    st.metric("Similarity Network Nodes", G_similarity.number_of_nodes())
                    st.metric("Similarity Network Edges", G_similarity.number_of_edges())
                    
                    # Communities detection (simplified)
                    if len(G_similarity.nodes()) > 3:
                        try:
                            communities = list(nx.community.greedy_modularity_communities(G_similarity))
                            st.write(f"**Detected Communities:** {len(communities)}")
                            for i, community in enumerate(communities):
                                st.write(f"Community {i+1}: {', '.join(list(community)[:5])}")
                        except:
                            st.info("Community detection not available for this network")
    
    # Temporal network
    if 'year' in data.columns and 'technique' in data.columns:
        with st.expander("📅 Temporal Evolution Network"):
            st.markdown("**Temporal Evolution of Techniques**")
            
            # Create temporal adjacency based on year differences
            temporal_edges = []
            technique_years = data.groupby('technique')['year'].agg(['min', 'max']).reset_index()
            
            for i, row1 in technique_years.iterrows():
                for j, row2 in technique_years.iterrows():
                    if i < j:
                        time_overlap = max(0, min(row1['max'], row2['max']) - max(row1['min'], row2['min']))
                        if time_overlap > 0:
                            temporal_edges.append((row1['technique'], row2['technique'], time_overlap))
            
            if temporal_edges:
                G_temporal = nx.Graph()
                for edge in temporal_edges:
                    G_temporal.add_edge(edge[0], edge[1], weight=edge[2])
                
                st.metric("Temporal Network Nodes", G_temporal.number_of_nodes())
                st.metric("Temporal Network Edges", G_temporal.number_of_edges())
                
                # Show temporal relationships
                temporal_df = pd.DataFrame(temporal_edges, columns=['Technique 1', 'Technique 2', 'Temporal Overlap'])
                temporal_df = temporal_df.sort_values('Temporal Overlap', ascending=False)
                
                st.write("**Strongest Temporal Relationships:**")
                st.dataframe(temporal_df.head(10))

def run_deep_insights(data, musical_analysis):
    """Run deep insights and sophisticated analysis"""
    
    st.markdown("### 🧠 Deep Insights")
    
    # Advanced statistical insights
    with st.expander("📊 Statistical Insights"):
        st.markdown("#### 🎯 Advanced Statistical Insights")
        
        numerical_cols = data.select_dtypes(include=[np.number]).columns.tolist()
        
        if numerical_cols:
            # Multi-dimensional analysis
            selected_vars = st.multiselect(
                "Select variables for multi-dimensional analysis:",
                numerical_cols,
                default=numerical_cols[:min(4, len(numerical_cols))]
            )
            
            if len(selected_vars) >= 2:
                # Principal Component Analysis
                pca = PCA(n_components=min(3, len(selected_vars)))
                pca_result = pca.fit_transform(StandardScaler().fit_transform(data[selected_vars]))
                
                explained_variance = pca.explained_variance_ratio_
                
                st.write("**Explained Variance by Component:**")
                for i, var in enumerate(explained_variance):
                    st.metric(f"PC{i+1}", f"{var:.3f} ({var*100:.1f}%)")
                
                # 3D visualization if possible
                if pca_result.shape[1] >= 3:
                    fig = px.scatter_3d(
                        x=pca_result[:, 0],
                        y=pca_result[:, 1],
                        z=pca_result[:, 2],
                        title="3D Principal Component Analysis",
                        labels={'x': 'PC1', 'y': 'PC2', 'z': 'PC3'}
                    )
                    fig.update_layout(height=600)
                    st.plotly_chart(fig, use_container_width=True)
    
    # Pattern insights
    with st.expander("🔍 Pattern Insights"):
        st.markdown("#### 🧠 Intelligent Pattern Recognition")
        
        if 'technique' in data.columns and 'cultural_origin' in data.columns:
            # Find rare combinations
            combination_counts = data.groupby(['technique', 'cultural_origin']).size().reset_index(name='count')
            rare_combinations = combination_counts[combination_counts['count'] <= 2]  # Rare combinations
            
            if len(rare_combinations) > 0:
                st.write("**Rare Technique-Culture Combinations:**")
                st.dataframe(rare_combinations)
            
            # Find dominant patterns
            dominant_patterns = combination_counts[combination_counts['count'] >= combination_counts['count'].quantile(0.8)]
            
            if len(dominant_patterns) > 0:
                st.write("**Dominant Patterns:**")
                st.dataframe(dominant_patterns)
    
    # Predictive insights
    with st.expander("🔮 Predictive Insights"):
        st.markdown("#### 🎯 Predictive Analysis")
        
        # Simple trend analysis
        if 'year' in data.columns:
            numerical_cols = data.select_dtypes(include=[np.number]).columns.tolist()
            
            if 'year' in numerical_cols:
                numerical_cols.remove('year')
            
            if numerical_cols:
                selected_predictor = st.selectbox("Select variable for trend prediction:", numerical_cols)
                
                # Linear trend analysis
                years = data['year'].values
                values = data[selected_predictor].values
                
                # Remove NaN values
                mask = ~(np.isnan(years) | np.isnan(values))
                years_clean = years[mask]
                values_clean = values[mask]
                
                if len(years_clean) > 2:
                    slope, intercept, r_value, p_value, std_err = stats.linregress(years_clean, values_clean)
                    
                    # Predict next 5 years
                    future_years = np.arange(data['year'].max() + 1, data['year'].max() + 6)
                    future_predictions = slope * future_years + intercept
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.metric("R-squared", f"{r_value**2:.3f}")
                        st.metric("P-value", f"{p_value:.3f}")
                        st.metric("Trend", "Increasing" if slope > 0 else "Decreasing")
                    
                    with col2:
                        fig = go.Figure()
                        
                        # Historical data
                        fig.add_trace(go.Scatter(
                            x=years_clean,
                            y=values_clean,
                            mode='markers',
                            name='Historical Data',
                            marker=dict(color='blue', size=6)
                        ))
                        
                        # Trend line
                        all_years = np.concatenate([years_clean, future_years])
                        trend_line = slope * all_years + intercept
                        
                        fig.add_trace(go.Scatter(
                            x=all_years,
                            y=trend_line,
                            mode='lines',
                            name='Trend Line',
                            line=dict(color='red', width=2)
                        ))
                        
                        # Predictions
                        fig.add_trace(go.Scatter(
                            x=future_years,
                            y=future_predictions,
                            mode='markers',
                            name='Predictions',
                            marker=dict(color='green', size=8, symbol='diamond')
                        ))
                        
                        fig.update_layout(
                            title=f"Trend Prediction for {selected_predictor}",
                            xaxis_title="Year",
                            yaxis_title=selected_predictor,
                            height=400
                        )
                        
                        st.plotly_chart(fig, use_container_width=True)
    
    # Cultural insights
    if musical_analysis:
        with st.expander("🌍 Cultural Insights"):
            st.markdown("#### 🎭 Deep Cultural Analysis")
            
            techniques = musical_analysis.get('techniques', [])
            instruments = musical_analysis.get('instruments', [])
            
            if techniques and instruments:
                # Cultural fusion analysis
                fusion_techniques = [tech for tech in techniques if 'fusion' in tech.get('name', '').lower() or 'hybrid' in tech.get('name', '').lower()]
                traditional_techniques = [tech for tech in techniques if 'traditional' in tech.get('name', '').lower()]
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("Fusion Techniques", len(fusion_techniques))
                    st.metric("Traditional Techniques", len(traditional_techniques))
                
                with col2:
                    fusion_ratio = len(fusion_techniques) / len(techniques) if techniques else 0
                    st.metric("Fusion Ratio", f"{fusion_ratio:.2f}")
                    st.metric("Total Techniques", len(techniques))
                
                # Cultural authenticity analysis
                if 'cultural_authenticity' in data.columns:
                    authenticity_by_origin = data.groupby('cultural_origin')['cultural_authenticity'].agg(['mean', 'std']).round(3)
                    
                    st.write("**Cultural Authenticity by Origin:**")
                    st.dataframe(authenticity_by_origin)

def run_predictive_analytics(data):
    """Run predictive analytics and forecasting"""
    
    st.markdown("### 📈 Predictive Analytics")
    
    # Time series forecasting
    if 'year' in data.columns:
        with st.expander("📅 Time Series Forecasting"):
            st.markdown("#### 🔮 Advanced Time Series Analysis")
            
            numerical_cols = [col for col in data.select_dtypes(include=[np.number]).columns if col != 'year']
            
            if numerical_cols:
                target_variable = st.selectbox("Select target variable for forecasting:", numerical_cols)
                forecast_horizon = st.slider("Forecast horizon (years):", 1, 10, 5)
                
                # Prepare time series data
                ts_data = data.groupby('year')[target_variable].mean().reset_index()
                ts_data = ts_data.sort_values('year')
                
                if len(ts_data) >= 3:
                    # Simple linear trend forecasting
                    years = ts_data['year'].values
                    values = ts_data[target_variable].values
                    
                    # Fit trend
                    slope, intercept, r_value, p_value, std_err = stats.linregress(years, values)
                    
                    # Forecast future
                    last_year = years[-1]
                    future_years = np.arange(last_year + 1, last_year + forecast_horizon + 1)
                    future_values = slope * future_years + intercept
                    
                    # Visualization
                    fig = go.Figure()
                    
                    # Historical data
                    fig.add_trace(go.Scatter(
                        x=years,
                        y=values,
                        mode='lines+markers',
                        name='Historical',
                        line=dict(color='blue', width=2)
                    ))
                    
                    # Trend line
                    all_years = np.concatenate([years, future_years])
                    trend_values = slope * all_years + intercept
                    
                    fig.add_trace(go.Scatter(
                        x=all_years,
                        y=trend_values,
                        mode='lines',
                        name='Trend',
                        line=dict(color='red', width=2, dash='dash')
                    ))
                    
                    # Forecast
                    fig.add_trace(go.Scatter(
                        x=future_years,
                        y=future_values,
                        mode='lines+markers',
                        name='Forecast',
                        line=dict(color='green', width=2),
                        marker=dict(size=8, symbol='diamond')
                    ))
                    
                    fig.update_layout(
                        title=f"{target_variable} Forecast for Next {forecast_horizon} Years",
                        xaxis_title="Year",
                        yaxis_title=target_variable,
                        height=500
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Forecast results
                    st.markdown("#### 📊 Forecast Results")
                    
                    forecast_df = pd.DataFrame({
                        'Year': future_years,
                        'Forecast': future_values,
                        'Trend': 'Increasing' if slope > 0 else 'Decreasing'
                    })
                    
                    st.dataframe(forecast_df.round(3))
                    
                    # Download forecast
                    csv = forecast_df.to_csv(index=False)
                    st.download_button(
                        label="📥 Download Forecast Data",
                        data=csv,
                        file_name=f"thai_jazz_forecast_{target_variable}.csv",
                        mime="text/csv"
                    )

def detect_outliers_advanced(series, method):
    """Advanced outlier detection"""
    try:
        if method == "IQR Method":
            Q1 = series.quantile(0.25)
            Q3 = series.quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            outliers = series[(series < lower_bound) | (series > upper_bound)].index
            
        elif method == "Z-Score Method":
            z_scores = np.abs(stats.zscore(series.dropna()))
            outliers = series.dropna()[z_scores > 3].index
            
        elif method == "Isolation Forest":
            iso_forest = IsolationForest(contamination=0.1, random_state=42)
            outlier_labels = iso_forest.fit_predict(series.values.reshape(-1, 1))
            outliers = series.index[outlier_labels == -1]
            
        elif method == "DBSCAN":
            scaler = StandardScaler()
            scaled_data = scaler.fit_transform(series.values.reshape(-1, 1))
            dbscan = DBSCAN(eps=0.5, min_samples=5)
            cluster_labels = dbscan.fit_predict(scaled_data)
            outliers = series.index[cluster_labels == -1]
            
        else:
            outliers = []
            
        return list(outliers)
    except:
        return []

def remove_outliers_advanced(data):
    """Remove outliers using advanced methods"""
    try:
        iso_forest = IsolationForest(contamination=0.05, random_state=42)
        outlier_labels = iso_forest.fit_predict(data)
        clean_mask = outlier_labels == 1
        return data[clean_mask]
    except:
        return data

def perform_clustering(data, n_clusters, method):
    """Perform clustering analysis"""
    try:
        from sklearn.cluster import KMeans, DBSCAN
        
        if method == "K-Means":
            kmeans = KMeans(n_clusters=n_clusters, random_state=42)
            clusters = kmeans.fit_predict(StandardScaler().fit_transform(data))
            return clusters
            
        elif method == "DBSCAN":
            dbscan = DBSCAN(eps=0.5, min_samples=5)
            clusters = dbscan.fit_predict(StandardScaler().fit_transform(data))
            return clusters
            
        elif method == "Hierarchical":
            from sklearn.cluster import AgglomerativeClustering
            hierarchical = AgglomerativeClustering(n_clusters=n_clusters)
            clusters = hierarchical.fit_predict(StandardScaler().fit_transform(data))
            return clusters
            
    except:
        return None

def detect_anomalies_advanced(data, method, contamination):
    """Advanced anomaly detection"""
    try:
        if method == "Isolation Forest":
            iso_forest = IsolationForest(contamination=contamination, random_state=42)
            anomaly_labels = iso_forest.fit_predict(data)
            anomalies = data.index[anomaly_labels == -1].tolist()
            return anomalies
            
        elif method == "DBSCAN":
            from sklearn.cluster import DBSCAN
            dbscan = DBSCAN(eps=0.3, min_samples=5)
            cluster_labels = dbscan.fit_predict(data)
            anomalies = data.index[cluster_labels == -1].tolist()
            return anomalies
            
        elif method == "Statistical Outliers":
            outliers = []
            for col in data.columns:
                series = data[col]
                Q1 = series.quantile(0.25)
                Q3 = series.quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 3 * IQR  # More strict for anomalies
                upper_bound = Q3 + 3 * IQR
                col_outliers = series[(series < lower_bound) | (series > upper_bound)].index
                outliers.extend(col_outliers.tolist())
            
            # Return unique anomalies
            return list(set(outliers))
            
    except:
        return []

def visualize_network_simple(G, title):
    """Simple network visualization"""
    try:
        import networkx as nx
        
        # Get positions using spring layout
        pos = nx.spring_layout(G, k=1, iterations=50)
        
        # Create edges
        edge_x = []
        edge_y = []
        for edge in G.edges():
            x0, y0 = pos[edge[0]]
            x1, y1 = pos[edge[1]]
            edge_x.extend([x0, x1, None])
            edge_y.extend([y0, y1, None])
        
        # Create nodes
        node_x = []
        node_y = []
        node_text = []
        for node in G.nodes():
            x, y = pos[node]
            node_x.append(x)
            node_y.append(y)
            node_text.append(node)
        
        # Create figure
        fig = go.Figure()
        
        # Add edges
        fig.add_trace(go.Scatter(
            x=edge_x,
            y=edge_y,
            mode='lines',
            line=dict(color='gray', width=1),
            hoverinfo='none'
        ))
        
        # Add nodes
        fig.add_trace(go.Scatter(
            x=node_x,
            y=node_y,
            mode='markers+text',
            marker=dict(size=10, color='lightblue', line=dict(width=2, color='darkblue')),
            text=node_text,
            textposition="top center",
            hoverinfo='text'
        ))
        
        fig.update_layout(
            title=title,
            showlegend=False,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            height=500
        )
        
        return fig
        
    except:
        # Return empty figure if networkx visualization fails
        return go.Figure()

if __name__ == "__main__":
    show_advanced_analytics()