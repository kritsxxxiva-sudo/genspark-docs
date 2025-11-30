#!/usr/bin/env python3
"""
Thai Jazz Music Analysis - Musical Explorer Page
Interactive exploration of Thai Jazz musical elements, instruments, and cultural context
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import random

def show_musical_explorer():
    """Main function to display the musical explorer page"""
    
    st.set_page_config(
        page_title="Thai Jazz Musical Explorer",
        page_icon="🎼",
        layout="wide"
    )
    
    st.markdown("# 🎼 Thai Jazz Musical Explorer")
    st.markdown("*Interactive exploration of Thai Jazz musical elements, instruments, and cultural fusion*")
    
    # Load data
    dataset = load_data()
    musical_analysis = load_musical_analysis()
    
    if dataset.empty:
        st.warning("Dataset not found. Creating sample data for demonstration.")
        dataset = create_sample_data()
    
    # Sidebar for exploration options
    with st.sidebar:
        st.markdown("### 🎛️ Explorer Options")
        
        # Exploration mode
        exploration_mode = st.radio(
            "Exploration Mode:",
            ["🎵 Musical Elements", "🎭 Cultural Context", "🎸 Instrument Explorer", "🎼 Technique Deep Dive"]
        )
        
        # Filter options
        if 'technique' in dataset.columns:
            techniques = dataset['technique'].unique()
            selected_techniques = st.multiselect(
                "Filter by Technique:",
                techniques,
                default=techniques[:3] if len(techniques) > 3 else techniques
            )
        else:
            selected_techniques = []
        
        # Cultural origin filter
        if 'cultural_origin' in dataset.columns:
            origins = dataset['cultural_origin'].unique()
            selected_origins = st.multiselect(
                "Filter by Cultural Origin:",
                origins,
                default=origins
            )
        else:
            selected_origins = []
    
    # Filter data
    filtered_data = filter_data(dataset, selected_techniques, selected_origins)
    
    # Route to appropriate exploration section
    if exploration_mode == "🎵 Musical Elements":
        explore_musical_elements(filtered_data, musical_analysis)
    elif exploration_mode == "🎭 Cultural Context":
        explore_cultural_context(filtered_data)
    elif exploration_mode == "🎸 Instrument Explorer":
        explore_instruments(musical_analysis)
    elif exploration_mode == "🎼 Technique Deep Dive":
        explore_techniques(filtered_data, musical_analysis)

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
        return {
            "techniques": [
                {"name": "Hybridization", "description": "Blending Thai traditional with jazz elements", "cultural_origin": "Thai-Jazz Fusion"},
                {"name": "Modal Jazz", "description": "Using modal scales in jazz context", "cultural_origin": "Contemporary Jazz"},
                {"name": "Khaen Integration", "description": "Incorporating traditional Thai khaen", "cultural_origin": "Traditional Thai"},
                {"name": "Saw Duang Fusion", "description": "Blending Thai fiddle with jazz", "cultural_origin": "Thai-Jazz Fusion"},
                {"name": "Polyrhythm", "description": "Multiple rhythmic patterns", "cultural_origin": "Contemporary Jazz"},
                {"name": "Call and Response", "description": "Traditional jazz interaction", "cultural_origin": "Contemporary Jazz"}
            ],
            "instruments": [
                {"name": "Khaen", "type": "Traditional Thai", "description": "Traditional mouth organ"},
                {"name": "Saw Duang", "type": "Traditional Thai", "description": "Thai two-string fiddle"},
                {"name": "Piano", "type": "Jazz", "description": "Standard jazz instrument"},
                {"name": "Saxophone", "type": "Jazz", "description": "Classic jazz instrument"},
                {"name": "Trumpet", "type": "Jazz", "description": "Brass jazz instrument"},
                {"name": "Guitar", "type": "Both", "description": "Used in both traditions"}
            ],
            "analysis": {
                "fusion_patterns": ["Rhythmic fusion", "Harmonic blending", "Instrumental combination"],
                "cultural_elements": ["Thai pentatonic scales", "Jazz harmony", "Traditional rhythms"]
            }
        }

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
    
    n_samples = 100
    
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

def filter_data(dataset, techniques, origins):
    """Filter data based on selections"""
    filtered = dataset.copy()
    
    if techniques:
        filtered = filtered[filtered['technique'].isin(techniques)]
    
    if origins:
        filtered = filtered[filtered['cultural_origin'].isin(origins)]
    
    return filtered

def explore_musical_elements(data, musical_analysis):
    """Explore musical elements interactively"""
    
    st.markdown("### 🎵 Musical Elements Explorer")
    
    # Musical elements overview
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Pieces", len(data))
        if 'technique' in data.columns:
            st.metric("Unique Techniques", data['technique'].nunique())
    
    with col2:
        if 'cultural_origin' in data.columns:
            st.metric("Cultural Origins", data['cultural_origin'].nunique())
        if 'complexity' in data.columns:
            st.metric("Complexity Levels", data['complexity'].nunique())
    
    with col3:
        if 'year' in data.columns:
            st.metric("Year Range", f"{data['year'].min()}-{data['year'].max()}")
        if 'tempo_bpm' in data.columns:
            avg_tempo = data['tempo_bpm'].mean()
            st.metric("Average Tempo", f"{avg_tempo:.0f} BPM")
    
    st.markdown("---")
    
    # Interactive musical element cards
    st.markdown("#### 🎯 Interactive Musical Cards")
    
    if 'technique' in data.columns:
        techniques = data['technique'].unique()
        selected_technique = st.selectbox("Select a technique to explore:", techniques)
        
        # Find technique details
        technique_info = None
        if 'techniques' in musical_analysis:
            for tech in musical_analysis['techniques']:
                if tech['name'] == selected_technique:
                    technique_info = tech
                    break
        
        if technique_info:
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                           border-radius: 15px; padding: 1.5rem; color: white; margin: 1rem 0;">
                    <h4>{technique_info['name']}</h4>
                    <p><strong>Origin:</strong> {technique_info.get('cultural_origin', 'Unknown')}</p>
                    <p><strong>Description:</strong></p>
                    <p>{technique_info.get('description', 'No description available')}</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                # Show examples of this technique
                technique_examples = data[data['technique'] == selected_technique]
                st.write(f"**Examples using {selected_technique}:** {len(technique_examples)} pieces")
                
                if len(technique_examples) > 0:
                    # Cultural origin distribution for this technique
                    origin_dist = technique_examples['cultural_origin'].value_counts()
                    
                    fig = px.pie(
                        values=origin_dist.values,
                        names=origin_dist.index,
                        title=f"Cultural Origins for {selected_technique}",
                        color_discrete_sequence=px.colors.qualitative.Set3
                    )
                    st.plotly_chart(fig, use_container_width=True)
    
    # Musical characteristics analysis
    st.markdown("#### 📊 Musical Characteristics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Tempo analysis
        if 'tempo_bpm' in data.columns and 'technique' in data.columns:
            tempo_by_technique = data.groupby('technique')['tempo_bpm'].mean().sort_values(ascending=False)
            
            fig = px.bar(
                x=tempo_by_technique.values,
                y=tempo_by_technique.index,
                orientation='h',
                title="Average Tempo by Technique",
                labels={'x': 'Average Tempo (BPM)', 'y': 'Technique'},
                color=tempo_by_technique.values,
                color_continuous_scale='viridis'
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Duration analysis
        if 'duration_minutes' in data.columns and 'technique' in data.columns:
            duration_by_technique = data.groupby('technique')['duration_minutes'].mean().sort_values(ascending=False)
            
            fig = px.bar(
                x=duration_by_technique.values,
                y=duration_by_technique.index,
                orientation='h',
                title="Average Duration by Technique",
                labels={'x': 'Average Duration (minutes)', 'y': 'Technique'},
                color=duration_by_technique.values,
                color_continuous_scale='plasma'
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    # Interactive exploration
    st.markdown("#### 🔍 Interactive Exploration")
    
    if len(data) > 0:
        # Sample random piece for exploration
        if st.button("🎲 Explore Random Piece"):
            random_piece = data.sample(1).iloc[0]
            
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%); 
                       border-radius: 15px; padding: 1.5rem; margin: 1rem 0;">
                <h4>🎵 {random_piece.get('title', 'Unknown Piece')}</h4>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                    <div><strong>Technique:</strong> {random_piece.get('technique', 'Unknown')}</div>
                    <div><strong>Cultural Origin:</strong> {random_piece.get('cultural_origin', 'Unknown')}</div>
                    <div><strong>Complexity:</strong> {random_piece.get('complexity', 'Unknown')}</div>
                    <div><strong>Year:</strong> {random_piece.get('year', 'Unknown')}</div>
                    <div><strong>Duration:</strong> {random_piece.get('duration_minutes', 0):.1f} minutes</div>
                    <div><strong>Tempo:</strong> {random_piece.get('tempo_bpm', 0)} BPM</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

def explore_cultural_context(data):
    """Explore cultural context and fusion patterns"""
    
    st.markdown("### 🎭 Cultural Context Explorer")
    
    # Cultural overview
    st.markdown("#### 🌍 Cultural Origins Overview")
    
    if 'cultural_origin' in data.columns:
        origins = data['cultural_origin'].unique()
        
        # Cultural origin cards
        cols = st.columns(min(len(origins), 4))
        
        for i, origin in enumerate(origins[:4]):
            with cols[i]:
                origin_data = data[data['cultural_origin'] == origin]
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
                           border-radius: 15px; padding: 1rem; margin: 0.5rem; text-align: center;">
                    <h5>{origin}</h5>
                    <p><strong>{len(origin_data)}</strong> pieces</p>
                    <p>Avg Tempo: <strong>{origin_data['tempo_bpm'].mean():.0f}</strong> BPM</p>
                </div>
                """, unsafe_allow_html=True)
    
    # Fusion complexity analysis
    st.markdown("#### 🎨 Fusion Complexity Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Fusion complexity by cultural origin
        if 'fusion_complexity' in data.columns and 'cultural_origin' in data.columns:
            fusion_by_origin = data.groupby('cultural_origin')['fusion_complexity'].agg(['mean', 'std']).round(2)
            
            fig = px.bar(
                x=fusion_by_origin.index,
                y=fusion_by_origin['mean'],
                error_y=fusion_by_origin['std'],
                title="Average Fusion Complexity by Cultural Origin",
                labels={'x': 'Cultural Origin', 'y': 'Fusion Complexity'},
                color=fusion_by_origin['mean'],
                color_continuous_scale='viridis'
            )
            fig.update_layout(xaxis_tickangle=-45, height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Instrumentation score by cultural origin
        if 'instrumentation_score' in data.columns and 'cultural_origin' in data.columns:
            instr_by_origin = data.groupby('cultural_origin')['instrumentation_score'].agg(['mean', 'std']).round(2)
            
            fig = px.bar(
                x=instr_by_origin.index,
                y=instr_by_origin['mean'],
                error_y=instr_by_origin['std'],
                title="Average Instrumentation Score by Cultural Origin",
                labels={'x': 'Cultural Origin', 'y': 'Instrumentation Score'},
                color=instr_by_origin['mean'],
                color_continuous_scale='plasma'
            )
            fig.update_layout(xaxis_tickangle=-45, height=400)
            st.plotly_chart(fig, use_container_width=True)
    
    # Cultural fusion patterns
    st.markdown("#### 🌟 Cultural Fusion Patterns")
    
    if 'technique' in data.columns and 'cultural_origin' in data.columns:
        # Create a heatmap of techniques vs cultural origins
        technique_origin_crosstab = pd.crosstab(data['technique'], data['cultural_origin'])
        
        fig = px.imshow(
            technique_origin_crosstab,
            title="Technique vs Cultural Origin Distribution",
            color_continuous_scale='Blues',
            aspect='auto'
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Interactive cultural explorer
    st.markdown("#### 🗺️ Interactive Cultural Explorer")
    
    if 'cultural_origin' in data.columns:
        selected_culture = st.selectbox("Select a cultural origin to explore:", data['cultural_origin'].unique())
        
        culture_data = data[data['cultural_origin'] == selected_culture]
        
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
                   border-radius: 15px; padding: 1.5rem; margin: 1rem 0;">
            <h4>🎭 {selected_culture}</h4>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;">
                <div><strong>Pieces:</strong> {len(culture_data)}</div>
                <div><strong>Unique Techniques:</strong> {culture_data['technique'].nunique()}</div>
                <div><strong>Avg Duration:</strong> {culture_data['duration_minutes'].mean():.1f} min</div>
                <div><strong>Tempo Range:</strong> {culture_data['tempo_bpm'].min():.0f}-{culture_data['tempo_bpm'].max():.0f} BPM</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Most common techniques for this culture
        if 'technique' in culture_data.columns:
            common_techniques = culture_data['technique'].value_counts().head(5)
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig = px.bar(
                    x=common_techniques.values,
                    y=common_techniques.index,
                    orientation='h',
                    title=f"Most Common Techniques in {selected_culture}",
                    labels={'x': 'Count', 'y': 'Technique'},
                    color=common_techniques.values,
                    color_continuous_scale='viridis'
                )
                st.plotly_chart(fig, use_container_width=True)

def explore_instruments(musical_analysis):
    """Explore musical instruments"""
    
    st.markdown("### 🎸 Instrument Explorer")
    
    instruments = musical_analysis.get('instruments', [])
    
    if not instruments:
        st.warning("No instrument data available")
        return
    
    # Instrument categories
    instrument_types = {}
    for instrument in instruments:
        inst_type = instrument.get('type', 'Unknown')
        if inst_type not in instrument_types:
            instrument_types[inst_type] = []
        instrument_types[inst_type].append(instrument)
    
    # Instrument type overview
    st.markdown("#### 🎪 Instrument Categories")
    
    cols = st.columns(len(instrument_types))
    
    for i, (inst_type, inst_list) in enumerate(instrument_types.items()):
        with cols[i]:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
                       border-radius: 15px; padding: 1rem; margin: 0.5rem; text-align: center;">
                <h5>{inst_type}</h5>
                <p><strong>{len(inst_list)}</strong> instruments</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Interactive instrument cards
    st.markdown("#### 🎨 Interactive Instrument Cards")
    
    all_instruments = []
    for inst_type, inst_list in instrument_types.items():
        for instrument in inst_list:
            instrument['type'] = inst_type
            all_instruments.append(instrument)
    
    if all_instruments:
        selected_instrument = st.selectbox(
            "Select an instrument to explore:",
            [inst['name'] for inst in all_instruments]
        )
        
        # Find selected instrument details
        instrument_details = next((inst for inst in all_instruments if inst['name'] == selected_instrument), None)
        
        if instrument_details:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                       border-radius: 15px; padding: 1.5rem; color: white; margin: 1rem 0;">
                <h4>🎵 {instrument_details['name']}</h4>
                <p><strong>Type:</strong> {instrument_details['type']}</p>
                <p><strong>Description:</strong> {instrument_details.get('description', 'No description available')}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Instrument comparison
    st.markdown("#### ⚖️ Instrument Comparison")
    
    if len(all_instruments) >= 2:
        selected_instruments = st.multiselect(
            "Select instruments to compare:",
            [inst['name'] for inst in all_instruments],
            default=[all_instruments[0]['name'], all_instruments[1]['name']]
        )
        
        if len(selected_instruments) >= 2:
            comparison_data = []
            for inst_name in selected_instruments:
                inst_details = next((inst for inst in all_instruments if inst['name'] == inst_name), None)
                if inst_details:
                    comparison_data.append({
                        'Instrument': inst_name,
                        'Type': inst_details['type'],
                        'Description': inst_details.get('description', '')
                    })
            
            if comparison_data:
                comparison_df = pd.DataFrame(comparison_data)
                st.dataframe(comparison_df, use_container_width=True)
    
    # Cultural instrument mapping
    st.markdown("#### 🌍 Cultural Instrument Mapping")
    
    # Create a simple mapping visualization
    if instrument_types:
        cultural_mapping = {
            'Traditional Thai': [inst['name'] for inst in all_instruments if inst['type'] == 'Traditional Thai'],
            'Jazz': [inst['name'] for inst in all_instruments if inst['type'] == 'Jazz'],
            'Both': [inst['name'] for inst in all_instruments if inst['type'] == 'Both']
        }
        
        for culture, instruments in cultural_mapping.items():
            if instruments:
                st.markdown(f"**{culture}:** {', '.join(instruments)}")

def explore_techniques(data, musical_analysis):
    """Explore musical techniques in detail"""
    
    st.markdown("### 🎼 Technique Deep Dive")
    
    # Technique analysis
    if 'technique' in data.columns:
        techniques = data['technique'].unique()
        
        st.markdown("#### 🔍 Technique Analysis")
        
        # Technique selection
        selected_technique = st.selectbox("Select a technique for deep analysis:", techniques)
        
        technique_data = data[data['technique'] == selected_technique]
        
        if len(technique_data) > 0:
            # Technique statistics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Pieces using this technique", len(technique_data))
                st.metric("Average Duration", f"{technique_data['duration_minutes'].mean():.1f} min")
            
            with col2:
                st.metric("Average Tempo", f"{technique_data['tempo_bpm'].mean():.0f} BPM")
                st.metric("Tempo Range", f"{technique_data['tempo_bpm'].min():.0f}-{technique_data['tempo_bpm'].max():.0f}")
            
            with col3:
                st.metric("Cultural Origins", technique_data['cultural_origin'].nunique())
                st.metric("Complexity Levels", technique_data['complexity'].nunique())
            
            # Technique evolution over time
            if 'year' in technique_data.columns:
                st.markdown("#### 📈 Technique Evolution")
                
                technique_evolution = technique_data.groupby('year').size().reset_index(name='count')
                
                fig = px.line(
                    technique_evolution,
                    x='year',
                    y='count',
                    title=f"Evolution of {selected_technique} Over Time",
                    labels={'year': 'Year', 'count': 'Number of Pieces'},
                    markers=True
                )
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
            
            # Technique characteristics
            st.markdown("#### ⚡ Technique Characteristics")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Complexity distribution
                if 'complexity' in technique_data.columns:
                    complexity_dist = technique_data['complexity'].value_counts()
                    
                    fig = px.pie(
                        values=complexity_dist.values,
                        names=complexity_dist.index,
                        title=f"Complexity Distribution for {selected_technique}",
                        color_discrete_map={'Simple': '#90EE90', 'Medium': '#FFD700', 'Complex': '#FF6347', 'Advanced': '#8B0000'}
                    )
                    st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Cultural origin distribution
                if 'cultural_origin' in technique_data.columns:
                    origin_dist = technique_data['cultural_origin'].value_counts()
                    
                    fig = px.bar(
                        x=origin_dist.index,
                        y=origin_dist.values,
                        title=f"Cultural Origins for {selected_technique}",
                        labels={'x': 'Cultural Origin', 'y': 'Count'},
                        color=origin_dist.values,
                        color_continuous_scale='viridis'
                    )
                    fig.update_layout(xaxis_tickangle=-45, height=400)
                    st.plotly_chart(fig, use_container_width=True)
    
    # Technique comparison
    st.markdown("#### ⚖️ Technique Comparison")
    
    if 'technique' in data.columns and len(data['technique'].unique()) >= 2:
        comparison_techniques = st.multiselect(
            "Select techniques to compare:",
            data['technique'].unique(),
            default=data['technique'].unique()[:2]
        )
        
        if len(comparison_techniques) >= 2:
            comparison_data = []
            
            for technique in comparison_techniques:
                tech_data = data[data['technique'] == technique]
                if len(tech_data) > 0:
                    comparison_data.append({
                        'Technique': technique,
                        'Count': len(tech_data),
                        'Avg_Duration': tech_data['duration_minutes'].mean(),
                        'Avg_Tempo': tech_data['tempo_bpm'].mean(),
                        'Cultural_Origins': tech_data['cultural_origin'].nunique(),
                        'Complexity_Levels': tech_data['complexity'].nunique()
                    })
            
            if comparison_data:
                comparison_df = pd.DataFrame(comparison_data)
                
                # Create comparison radar chart
                categories = ['Avg_Duration', 'Avg_Tempo', 'Cultural_Origins', 'Complexity_Levels']
                
                fig = go.Figure()
                
                for _, row in comparison_df.iterrows():
                    fig.add_trace(go.Scatterpolar(
                        r=[row[cat] for cat in categories],
                        theta=categories,
                        fill='toself',
                        name=row['Technique']
                    ))
                
                fig.update_layout(
                    polar=dict(
                        radialaxis=dict(
                            visible=True,
                            range=[0, max(comparison_df[cat].max() for cat in categories)]
                        )),
                    showlegend=True,
                    title="Technique Comparison Radar Chart",
                    height=500
                )
                
                st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    show_musical_explorer()