#!/usr/bin/env python3
"""
Thai Jazz Music Analysis - Data Visualization Dashboard
Interactive charts and data exploration for Thai Jazz musical analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from collections import Counter
import numpy as np

def show_data_dashboard():
    """Main function to display the data dashboard"""
    
    st.set_page_config(
        page_title="Thai Jazz Data Dashboard",
        page_icon="📊",
        layout="wide"
    )
    
    st.markdown("# 📊 Thai Jazz Data Dashboard")
    st.markdown("*Interactive exploration of Thai Jazz musical data and cultural fusion patterns*")
    
    # Load data
    dataset = load_data()
    musical_data = load_musical_analysis()
    
    if dataset.empty:
        st.warning("Dataset not found. Creating sample data for demonstration.")
        dataset = create_sample_data()
    
    # Sidebar filters
    with st.sidebar:
        st.markdown("### 🎛️ Filters")
        
        # Technique filter
        if 'technique' in dataset.columns:
            techniques = dataset['technique'].unique()
            selected_techniques = st.multiselect(
                "Select Techniques:",
                techniques,
                default=techniques[:5] if len(techniques) > 5 else techniques
            )
        else:
            selected_techniques = []
        
        # Cultural origin filter
        if 'cultural_origin' in dataset.columns:
            origins = dataset['cultural_origin'].unique()
            selected_origins = st.multiselect(
                "Select Cultural Origins:",
                origins,
                default=origins
            )
        else:
            selected_origins = []
        
        # Complexity filter
        if 'complexity' in dataset.columns:
            complexities = dataset['complexity'].unique()
            selected_complexities = st.multiselect(
                "Select Complexity:",
                complexities,
                default=complexities
            )
        else:
            selected_complexities = []
    
    # Filter dataset
    filtered_data = filter_dataset(dataset, selected_techniques, selected_origins, selected_complexities)
    
    # Dashboard sections
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        st.metric("Total Records", len(filtered_data))
    with col2:
        if 'technique' in filtered_data.columns:
            st.metric("Unique Techniques", filtered_data['technique'].nunique())
        else:
            st.metric("Unique Techniques", 0)
    with col3:
        if 'cultural_origin' in filtered_data.columns:
            st.metric("Cultural Origins", filtered_data['cultural_origin'].nunique())
        else:
            st.metric("Cultural Origins", 0)
    
    st.markdown("---")
    
    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "🎯 Technique Analysis", "🌍 Cultural Analysis", "🔍 Detailed Exploration"])
    
    with tab1:
        show_overview_charts(filtered_data)
    
    with tab2:
        show_technique_analysis(filtered_data)
    
    with tab3:
        show_cultural_analysis(filtered_data)
    
    with tab4:
        show_detailed_exploration(filtered_data, musical_data)

def load_data():
    """Load the Thai Jazz dataset"""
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

def filter_dataset(dataset, techniques, origins, complexities):
    """Filter dataset based on selections"""
    filtered = dataset.copy()
    
    if techniques:
        filtered = filtered[filtered['technique'].isin(techniques)]
    
    if origins:
        filtered = filtered[filtered['cultural_origin'].isin(origins)]
    
    if complexities:
        filtered = filtered[filtered['complexity'].isin(complexities)]
    
    return filtered

def show_overview_charts(data):
    """Display overview charts"""
    
    st.markdown("### 📈 Overview Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Technique distribution
        if 'technique' in data.columns:
            technique_counts = data['technique'].value_counts().head(10)
            fig = px.bar(
                x=technique_counts.index, 
                y=technique_counts.values,
                title="Top 10 Musical Techniques",
                labels={'x': 'Technique', 'y': 'Count'},
                color=technique_counts.values,
                color_continuous_scale='viridis'
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Cultural origin distribution
        if 'cultural_origin' in data.columns:
            origin_counts = data['cultural_origin'].value_counts()
            fig = px.pie(
                values=origin_counts.values,
                names=origin_counts.index,
                title="Cultural Origin Distribution",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    # Complexity analysis
    if 'complexity' in data.columns:
        col3, col4 = st.columns(2)
        
        with col3:
            complexity_counts = data['complexity'].value_counts()
            fig = px.bar(
                x=complexity_counts.index,
                y=complexity_counts.values,
                title="Complexity Distribution",
                labels={'x': 'Complexity', 'y': 'Count'},
                color=complexity_counts.index,
                color_discrete_map={'Simple': '#90EE90', 'Medium': '#FFD700', 'Complex': '#FF6347', 'Advanced': '#8B0000'}
            )
            fig.update_layout(height=350)
            st.plotly_chart(fig, use_container_width=True)
        
        with col4:
            # Year distribution
            if 'year' in data.columns:
                fig = px.histogram(
                    data, 
                    x='year',
                    title="Distribution by Year",
                    nbins=20,
                    color_discrete_sequence=['#636EFA']
                )
                fig.update_layout(height=350)
                st.plotly_chart(fig, use_container_width=True)

def show_technique_analysis(data):
    """Display technique analysis charts"""
    
    st.markdown("### 🎯 Technique Analysis")
    
    if 'technique' not in data.columns:
        st.warning("No technique data available")
        return
    
    # Technique vs Cultural Origin heatmap
    if 'cultural_origin' in data.columns:
        technique_origin_crosstab = pd.crosstab(data['technique'], data['cultural_origin'])
        
        fig = px.imshow(
            technique_origin_crosstab,
            title="Technique vs Cultural Origin Heatmap",
            color_continuous_scale='Blues',
            aspect='auto'
        )
        fig.update_layout(height=600)
        st.plotly_chart(fig, use_container_width=True)
    
    # Technique complexity analysis
    if 'complexity' in data.columns:
        col1, col2 = st.columns(2)
        
        with col1:
            technique_complexity = pd.crosstab(data['technique'], data['complexity'])
            technique_complexity_pct = technique_complexity.div(technique_complexity.sum(axis=1), axis=0) * 100
            
            fig = px.imshow(
                technique_complexity_pct,
                title="Technique Complexity Distribution (%)",
                color_continuous_scale='RdYlBu_r',
                aspect='auto'
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Top techniques by complexity
            complexity_order = ['Simple', 'Medium', 'Complex', 'Advanced']
            complexity_data = []
            
            for complexity in complexity_order:
                if complexity in data['complexity'].values:
                    subset = data[data['complexity'] == complexity]
                    top_techniques = subset['technique'].value_counts().head(5)
                    for technique, count in top_techniques.items():
                        complexity_data.append({
                            'Complexity': complexity,
                            'Technique': technique,
                            'Count': count
                        })
            
            if complexity_data:
                complexity_df = pd.DataFrame(complexity_data)
                fig = px.bar(
                    complexity_df,
                    x='Count',
                    y='Technique',
                    color='Complexity',
                    title="Top Techniques by Complexity Level",
                    orientation='h',
                    color_discrete_map={'Simple': '#90EE90', 'Medium': '#FFD700', 'Complex': '#FF6347', 'Advanced': '#8B0000'}
                )
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)

def show_cultural_analysis(data):
    """Display cultural analysis charts"""
    
    st.markdown("### 🌍 Cultural Analysis")
    
    if 'cultural_origin' not in data.columns:
        st.warning("No cultural origin data available")
        return
    
    # Cultural origin timeline
    if 'year' in data.columns:
        fig = px.scatter(
            data,
            x='year',
            y='cultural_origin',
            size='fusion_complexity' if 'fusion_complexity' in data.columns else None,
            title="Cultural Origins Timeline",
            labels={'year': 'Year', 'cultural_origin': 'Cultural Origin'},
            color='cultural_origin',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Cultural fusion analysis
    if 'fusion_complexity' in data.columns and 'cultural_origin' in data.columns:
        col1, col2 = st.columns(2)
        
        with col1:
            # Average fusion complexity by cultural origin
            fusion_by_origin = data.groupby('cultural_origin')['fusion_complexity'].mean().sort_values(ascending=False)
            
            fig = px.bar(
                x=fusion_by_origin.index,
                y=fusion_by_origin.values,
                title="Average Fusion Complexity by Cultural Origin",
                labels={'x': 'Cultural Origin', 'y': 'Average Fusion Complexity'},
                color=fusion_by_origin.values,
                color_continuous_scale='viridis'
            )
            fig.update_layout(height=400, xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Instrumentation score by cultural origin
            if 'instrumentation_score' in data.columns:
                instr_by_origin = data.groupby('cultural_origin')['instrumentation_score'].mean().sort_values(ascending=False)
                
                fig = px.bar(
                    x=instr_by_origin.index,
                    y=instr_by_origin.values,
                    title="Average Instrumentation Score by Cultural Origin",
                    labels={'x': 'Cultural Origin', 'y': 'Instrumentation Score'},
                    color=instr_by_origin.values,
                    color_continuous_scale='plasma'
                )
                fig.update_layout(height=400, xaxis_tickangle=-45)
                st.plotly_chart(fig, use_container_width=True)

def show_detailed_exploration(data, musical_data):
    """Display detailed data exploration"""
    
    st.markdown("### 🔍 Detailed Exploration")
    
    # Data table with filters
    st.markdown("#### 📋 Data Table")
    
    # Column selection
    available_columns = data.columns.tolist()
    selected_columns = st.multiselect(
        "Select columns to display:",
        available_columns,
        default=available_columns[:min(8, len(available_columns))]
    )
    
    if selected_columns:
        display_data = data[selected_columns]
        
        # Search functionality
        search_term = st.text_input("Search in data:", placeholder="Enter search term...")
        if search_term:
            mask = display_data.astype(str).apply(lambda x: x.str.contains(search_term, case=False, na=False)).any(axis=1)
            display_data = display_data[mask]
        
        st.dataframe(display_data, use_container_width=True)
        
        # Download button
        csv = display_data.to_csv(index=False)
        st.download_button(
            label="📥 Download filtered data as CSV",
            data=csv,
            file_name="thai_jazz_filtered_data.csv",
            mime="text/csv"
        )
    
    # Statistical summary
    st.markdown("#### 📊 Statistical Summary")
    
    if st.checkbox("Show detailed statistics"):
        st.write("Dataset Shape:", data.shape)
        st.write("Column Types:", data.dtypes.to_dict())
        
        # Numerical columns summary
        numerical_cols = data.select_dtypes(include=[np.number]).columns
        if len(numerical_cols) > 0:
            st.write("Numerical Statistics:")
            st.write(data[numerical_cols].describe())
        
        # Categorical columns summary
        categorical_cols = data.select_dtypes(include=['object']).columns
        if len(categorical_cols) > 0:
            st.write("Categorical Columns Summary:")
            for col in categorical_cols:
                st.write(f"**{col}:**")
                st.write(data[col].value_counts().head(10))
    
    # Correlation analysis
    numerical_data = data.select_dtypes(include=[np.number])
    if len(numerical_data.columns) > 1:
        st.markdown("#### 🔗 Correlation Analysis")
        
        fig = px.imshow(
            numerical_data.corr(),
            title="Correlation Matrix of Numerical Variables",
            color_continuous_scale='RdBu_r',
            aspect='auto'
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Musical analysis data
    if musical_data and st.checkbox("Show musical analysis data"):
        st.markdown("#### 🎼 Musical Analysis Data")
        
        if 'techniques' in musical_data:
            st.write("Techniques:", len(musical_data['techniques']))
            st.write(musical_data['techniques'][:10])  # Show first 10
        
        if 'instruments' in musical_data:
            st.write("Instruments:", len(musical_data['instruments']))
            st.write(musical_data['instruments'][:10])  # Show first 10

if __name__ == "__main__":
    show_data_dashboard()