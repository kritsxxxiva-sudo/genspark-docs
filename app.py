#!/usr/bin/env python3
"""
Thai Jazz Music Analysis Web Application
Main application entry point with navigation and overview
"""

import streamlit as st
import pandas as pd
import json
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

# Page configuration
st.set_page_config(
    page_title="Thai Jazz Music Analysis",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Thai Jazz theme
def add_custom_css():
    st.markdown("""
    <style>
    /* Thai Jazz color scheme */
    :root {
        --thai-gold: #D4AF37;
        --thai-red: #B22222;
        --jazz-blue: #1E3A8A;
        --warm-amber: #FF8C00;
        --deep-purple: #4B0082;
    }
    
    .main-header {
        background: linear-gradient(135deg, var(--thai-gold), var(--warm-amber));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        text-align: center;
        color: var(--jazz-blue);
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 15px;
        padding: 1.5rem;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin: 0.5rem;
        text-align: center;
    }
    
    .feature-card {
        background: white;
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        border-left: 5px solid var(--thai-red);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, var(--thai-gold), var(--warm-amber));
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    
    /* Sidebar styling */
    .css-1d391kg {  /* Sidebar background */
        background: linear-gradient(180deg, var(--jazz-blue), var(--deep-purple));
    }
    
    .css-1d391kg .css-1v3fvcr {  /* Sidebar text */
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# Load data functions
@st.cache_data
def load_musical_analysis():
    """Load musical analysis data"""
    try:
        with open('musical_analysis.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"techniques": [], "instruments": [], "analysis": {}}

@st.cache_data
def load_dataset():
    """Load the main dataset"""
    try:
        return pd.read_csv('thai_jazz_dataset.csv')
    except FileNotFoundError:
        # Create sample data if file doesn't exist
        return pd.DataFrame({
            'title': ['Sample Thai Jazz Piece'],
            'technique': ['Hybridization'],
            'cultural_origin': ['Thai-Jazz Fusion'],
            'complexity': ['Medium']
        })

@st.cache_data
def load_ml_features():
    """Load ML features dataset"""
    try:
        return pd.read_csv('thai_jazz_ml_features.csv')
    except FileNotFoundError:
        return pd.DataFrame()

# Main application
def main():
    add_custom_css()
    
    # Sidebar navigation
    with st.sidebar:
        st.image("🎵", width=50)
        st.title("Thai Jazz Analysis")
        st.markdown("---")
        
        # Navigation
        page = st.radio(
            "Navigate to:",
            ["🏠 Home", "📊 Data Dashboard", "🤖 ML Analysis", "🎼 Musical Explorer", "🔬 Advanced Analytics"],
            index=0
        )
        
        st.markdown("---")
        st.markdown("### Quick Stats")
        
        # Load data for stats
        dataset = load_dataset()
        ml_features = load_ml_features()
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Dataset Size", f"{len(dataset)} records")
        with col2:
            st.metric("ML Features", f"{len(ml_features.columns)}" if not ml_features.empty else "0")
    
    # Route to appropriate page
    if page == "🏠 Home":
        show_home_page()
    elif page == "📊 Data Dashboard":
        import pages.data_dashboard as dd
        dd.show_data_dashboard()
    elif page == "🤖 ML Analysis":
        import pages.ml_analysis as ml
        ml.show_ml_analysis()
    elif page == "🎼 Musical Explorer":
        import pages.musical_explorer as me
        me.show_musical_explorer()
    elif page == "🔬 Advanced Analytics":
        import pages.advanced_analytics as aa
        aa.show_advanced_analytics()

def show_home_page():
    """Display the home page with overview and navigation"""
    
    # Header
    st.markdown('<div class="main-header">Thai Jazz Music Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Exploring the Fusion of Thai Traditional Music and Jazz</div>', unsafe_allow_html=True)
    
    # Load data
    dataset = load_dataset()
    ml_features = load_ml_features()
    musical_data = load_musical_analysis()
    
    # Key metrics
    st.markdown("### 📈 Project Overview")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>{len(dataset)}</h3>
            <p>Musical Pieces</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        unique_techniques = len(set(dataset.get('technique', []))) if not dataset.empty else 0
        st.markdown(f"""
        <div class="metric-card">
            <h3>{unique_techniques}</h3>
            <p>Unique Techniques</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        ml_cols = len(ml_features.columns) if not ml_features.empty else 0
        st.markdown(f"""
        <div class="metric-card">
            <h3>{ml_cols}</h3>
            <p>ML Features</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        cultural_origins = len(set(dataset.get('cultural_origin', []))) if not dataset.empty else 0
        st.markdown(f""
        <div class="metric-card">
            <h3>{cultural_origins}</h3>
            <p>Cultural Origins</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Project description
    st.markdown("---")
    st.markdown("### 🎵 About This Project")
    st.write("""
    This comprehensive analysis explores the fascinating intersection of Thai traditional music and jazz, 
    creating a unique musical fusion that represents cultural harmony and artistic innovation.
    
    Our project analyzes musical techniques, cultural elements, and hybridization methods found in Thai Jazz compositions,
    providing insights into how these two distinct musical traditions blend together.
    """)
    
    # Features overview
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>📊 Data Dashboard</h4>
            <p>Interactive visualizations of musical data, techniques, and cultural patterns</p>
            <ul>
                <li>Technique distribution analysis</li>
                <li>Cultural fusion patterns</li>
                <li>Complexity analysis</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Explore Data Dashboard"):
            st.switch_page("pages/data_dashboard.py")
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>🤖 Machine Learning</h4>
            <p>Advanced analytics and predictive modeling for musical classification</p>
            <ul>
                <li>Technique classification models</li>
                <li>Cultural origin prediction</li>
                <li>Pattern recognition</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Try ML Analysis"):
            st.switch_page("pages/ml_analysis.py")
    
    # Additional features
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h4>🎼 Musical Explorer</h4>
            <p>Interactive exploration of Thai Jazz musical elements and examples</p>
            <ul>
                <li>Instrument identification</li>
                <li>Technique demonstrations</li>
                <li>Cultural context</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Explore Music"):
            st.switch_page("pages/musical_explorer.py")
    
    with col4:
        st.markdown("""
        <div class="feature-card">
            <h4>🔬 Advanced Analytics</h4>
            <p>Deep insights and sophisticated analysis of musical patterns</p>
            <ul>
                <li>Statistical analysis</li>
                <li>Pattern discovery</li>
                <li>Trend analysis</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("Advanced Analytics"):
            st.switch_page("pages/advanced_analytics.py")
    
    # Dataset preview
    if not dataset.empty:
        st.markdown("---")
        st.markdown("### 📋 Dataset Preview")
        st.dataframe(dataset.head(10))
        
        if st.checkbox("Show dataset statistics"):
            st.write("Dataset Shape:", dataset.shape)
            st.write("Column Types:", dataset.dtypes.to_dict())
            if hasattr(dataset, 'describe'):
                st.write("Numerical Statistics:", dataset.describe())
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666;">
        <p>Thai Jazz Music Analysis Project | Built with Streamlit | 🎵 Music meets Technology</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()