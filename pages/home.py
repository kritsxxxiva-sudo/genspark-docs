"""
Home page for Thai Jazz Music Analysis Application
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

def show_home_page():
    """Display the home page content"""
    
    # Load data
    @st.cache_data
    def load_sample_data():
        # Sample Thai Jazz data for demonstration
        data = {
            'Year': [2018, 2019, 2020, 2021, 2022, 2023],
            'Thai_Jazz_Pieces': [12, 18, 25, 32, 28, 35],
            'Traditional_Influences': [8, 12, 15, 18, 16, 22],
            'Fusion_Score': [6.5, 7.2, 8.1, 8.5, 8.0, 8.8],
            'Cultural_Impact': [7.0, 7.5, 8.0, 8.5, 8.2, 9.0]
        }
        return pd.DataFrame(data)
    
    # Hero section
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ## 🎼 Welcome to Thai Jazz Music Analysis
        
        Discover the fascinating world where **Thai traditional music** meets **contemporary jazz**.
        This application provides comprehensive analysis of musical fusion, cultural patterns, and
        machine learning insights into Thai Jazz compositions.
        
        ### 🌟 Key Features
        - **Interactive Data Dashboard** - Explore musical datasets with rich visualizations
        - **Machine Learning Analysis** - Train models to classify and predict musical patterns  
        - **Musical Explorer** - Dive deep into specific compositions and techniques
        - **Advanced Analytics** - Statistical analysis and correlation studies
        - **API Access** - Programmatic access to datasets and analysis results
        """)
    
    with col2:
        st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Thai_traditional_music_instruments.jpg/800px-Thai_traditional_music_instruments.jpg", 
                caption="Traditional Thai Instruments", use_column_width=True)
    
    st.divider()
    
    # Key metrics
    st.markdown("### 📊 Project Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📚 Dataset Size",
            value="680+ Pages",
            delta="From dissertation"
        )
    
    with col2:
        st.metric(
            label="🎵 Musical Pieces",
            value="60+ Analyzed",
            delta="With full metadata"
        )
    
    with col3:
        st.metric(
            label="🤖 ML Features",
            value="25+ Dimensions",
            delta="Cultural & musical"
        )
    
    with col4:
        st.metric(
            label="🌏 Cultural Elements",
            value="30+ Identified",
            delta="Thai + Jazz fusion"
        )
    
    st.divider()
    
    # Interactive visualization section
    st.markdown("### 📈 Thai Jazz Evolution Trends")
    
    df = load_sample_data()
    
    # Create interactive chart
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Thai Jazz Compositions', 'Traditional Influences', 'Fusion Quality Score', 'Cultural Impact'),
        specs=[[{"secondary_y": True}, {"secondary_y": True}],
               [{"secondary_y": True}, {"secondary_y": True}]]
    )
    
    # Thai Jazz Pieces over time
    fig.add_trace(
        go.Scatter(x=df['Year'], y=df['Thai_Jazz_Pieces'], 
                  mode='lines+markers', name='Thai Jazz Pieces',
                  line=dict(color='#FF6B35', width=3)),
        row=1, col=1
    )
    
    # Traditional Influences
    fig.add_trace(
        go.Scatter(x=df['Year'], y=df['Traditional_Influences'],
                  mode='lines+markers', name='Traditional Influences',
                  line=dict(color='#2C5F2D', width=3)),
        row=1, col=2
    )
    
    # Fusion Score
    fig.add_trace(
        go.Scatter(x=df['Year'], y=df['Fusion_Score'],
                  mode='lines+markers', name='Fusion Quality',
                  line=dict(color='#764BA2', width=3)),
        row=2, col=1
    )
    
    # Cultural Impact
    fig.update_xaxes(title_text="Year", row=1, col=1)
    fig.update_yaxes(title_text="Number of Pieces", row=1, col=1)
    fig.update_xaxes(title_text="Year", row=1, col=2)
    fig.update_yaxes(title_text="Influence Count", row=1, col=2)
    fig.update_xaxes(title_text="Year", row=2, col=1)
    fig.update_yaxes(title_text="Score (1-10)", row=2, col=1)
    
    fig.update_layout(height=600, showlegend=True)
    st.plotly_chart(fig, use_container_width=True)
    
    st.divider()
    
    # Quick start guide
    st.markdown("### 🚀 Quick Start Guide")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 📊 **Data Dashboard**
        - Explore interactive charts and graphs
        - Filter and analyze musical data
        - Export visualizations
        - Compare different time periods
        """)
        
        if st.button("🎯 Go to Data Dashboard", type="primary"):
            st.switch_page("data_dashboard")
    
    with col2:
        st.markdown("""
        #### 🤖 **ML Analysis**
        - Train machine learning models
        - Predict musical patterns
        - Classify fusion types
        - Evaluate model performance
        """)
        
        if st.button("🧠 Go to ML Analysis", type="primary"):
            st.switch_page("ml_analysis")
    
    st.divider()
    
    # Technical details
    with st.expander("🔧 Technical Details"):
        st.markdown("""
        ### Technology Stack
        - **Frontend**: Streamlit with custom CSS
        - **Data Processing**: Pandas, NumPy
        - **Visualization**: Plotly, Altair
        - **Machine Learning**: Scikit-learn, TensorFlow (optional)
        - **API**: FastAPI (for backend services)
        - **Deployment**: Cloud-ready with Docker support
        
        ### Data Sources
        - Primary: `thai_jazz_dataset.csv` - Main dataset with 680+ analyzed pieces
        - Features: `thai_jazz_ml_features.csv` - ML-ready feature matrix
        - Analysis: `musical_analysis.json` - Detailed musical analysis results
        - Metadata: Various JSON files with cultural and technical information
        """)
    
    # Recent updates
    with st.expander("🆕 Recent Updates"):
        st.markdown("""
        ### Version 1.0.0 (Current)
        - ✅ Interactive web application launched
        - ✅ Multi-page navigation implemented
        - ✅ Data visualization dashboard
        - ✅ Machine learning analysis tools
        - ✅ API documentation and access
        
        ### Upcoming Features
        - 🔄 Real-time audio analysis
        - 🔄 Mobile-responsive design
        - 🔄 User authentication system
        - 🔄 Collaborative filtering recommendations
        """)