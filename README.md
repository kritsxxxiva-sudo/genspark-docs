# 🎵 Thai Jazz Music Analysis Web Application

A comprehensive web application for analyzing Thai Jazz musical fusion, featuring interactive visualizations, machine learning analysis, and a REST API.

## 🌟 Features

### 📊 Interactive Dashboard
- **Data Visualization Dashboard** - Interactive charts and graphs for exploring Thai Jazz data
- **Technique Analysis** - Deep dive into musical techniques and their cultural origins
- **Cultural Context Explorer** - Understanding the fusion of Thai and Jazz elements

### 🤖 Machine Learning
- **Classification Models** - Train models to classify musical techniques and cultural origins
- **Clustering Analysis** - Discover hidden patterns in musical data
- **Dimensionality Reduction** - Visualize high-dimensional musical features
- **Ensemble Methods** - Combine multiple models for better predictions

### 🎼 Musical Explorer
- **Interactive Elements** - Explore musical techniques, instruments, and cultural fusion
- **Audio Integration** - (Placeholder for future audio examples)
- **Cultural Context** - Deep insights into Thai-Jazz fusion patterns

### 🔬 Advanced Analytics
- **Statistical Analysis** - Hypothesis testing, confidence intervals, normality tests
- **Pattern Discovery** - Advanced clustering, anomaly detection, association mining
- **Network Analysis** - Relationship networks between techniques and cultural origins
- **Predictive Analytics** - Time series forecasting and trend analysis

### 🌐 REST API
- **Dataset Access** - RESTful endpoints for accessing musical data
- **Filtering & Search** - Advanced filtering and search capabilities
- **Export Functionality** - Export data in various formats (CSV, JSON)
- **Real-time Analytics** - Live data processing and analysis

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. **Clone the repository** (or download the files):
```bash
git clone https://github.com/kritsxxxiva-sudo/genspark-docs.git
cd genspark-docs
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the Streamlit application**:
```bash
streamlit run app.py
```

4. **Run the API server** (in a separate terminal):
```bash
python api_server.py
```

5. **Access the applications**:
   - **Web App**: http://localhost:8501
   - **API Docs**: http://localhost:8000/docs

## 📁 Project Structure

```
thai-jazz-analysis/
├── app.py                    # Main Streamlit application
├── api_server.py              # FastAPI REST API server
├── requirements.txt           # Python dependencies
├── pages/                     # Streamlit page modules
│   ├── data_dashboard.py      # Data visualization dashboard
│   ├── ml_analysis.py          # Machine learning analysis
│   ├── musical_explorer.py     # Musical elements explorer
│   └── advanced_analytics.py   # Advanced statistical analysis
├── data/                      # Data files (created automatically)
│   ├── thai_jazz_dataset.csv          # Main dataset
│   ├── thai_jazz_ml_features.csv      # ML features
│   └── musical_analysis.json            # Musical analysis data
└── README.md                  # This file
```

## 🎯 Usage Examples

### Web Application

1. **Navigate through different sections** using the sidebar:
   - 🏠 **Home** - Project overview and quick stats
   - 📊 **Data Dashboard** - Interactive data visualizations
   - 🤖 **ML Analysis** - Machine learning models and predictions
   - 🎼 **Musical Explorer** - Interactive musical elements exploration
   - 🔬 **Advanced Analytics** - Sophisticated statistical analysis

2. **Filter and explore data** using the interactive controls
3. **Export results** and trained models for further use

### REST API

#### Get Dataset Records
```bash
curl "http://localhost:8000/api/v1/dataset?page=1&per_page=10"
```

#### Filter Dataset
```bash
curl -X POST "http://localhost:8000/api/v1/dataset/filter" \
  -H "Content-Type: application/json" \
  -d '{
    "technique": ["Hybridization", "Modal Jazz"],
    "cultural_origin": ["Thai-Jazz Fusion"],
    "limit": 20
  }'
```

#### Search Dataset
```bash
curl "http://localhost:8000/api/v1/search?q=improvisation&fields=technique,cultural_origin"
```

#### Export Dataset
```bash
curl "http://localhost:8000/api/v1/export/csv?technique=Hybridization" -o exported_data.csv
```

## 🔧 Configuration

### Environment Variables
- `PORT` - API server port (default: 8000)
- `STREAMLIT_PORT` - Streamlit app port (default: 8501)

### Customization
- Modify `app.py` to change the main application theme and layout
- Update individual page files in `/pages/` for specific functionality
- Configure API endpoints in `api_server.py`

## 📊 Data Schema

### Main Dataset (`thai_jazz_dataset.csv`)
- `id` - Unique identifier
- `title` - Musical piece title
- `technique` - Musical technique used
- `cultural_origin` - Cultural origin/fusion type
- `complexity` - Complexity level (Simple/Medium/Complex/Advanced)
- `year` - Year of creation
- `duration_minutes` - Duration in minutes
- `tempo_bpm` - Tempo in beats per minute
- `key_signature` - Musical key
- `time_signature` - Time signature
- `instrumentation_score` - Instrumentation complexity score
- `fusion_complexity` - Cultural fusion complexity score

### ML Features Dataset (`thai_jazz_ml_features.csv`)
- Encoded and normalized features for machine learning
- Various musical and cultural feature combinations

### Musical Analysis (`musical_analysis.json`)
- Detailed analysis of techniques, instruments, and cultural elements
- Fusion patterns and complexity metrics

## 🧪 Machine Learning Models

The application supports various ML models:

### Classification
- **Random Forest** - Ensemble method for technique classification
- **Gradient Boosting** - Advanced boosting for complex patterns
- **Logistic Regression** - Linear classification with probability outputs
- **Support Vector Machines** - Kernel-based classification

### Clustering
- **K-Means** - Centroid-based clustering
- **DBSCAN** - Density-based clustering for anomaly detection
- **Hierarchical** - Tree-based clustering for nested patterns

### Dimensionality Reduction
- **PCA** - Principal Component Analysis for feature compression
- **t-SNE** - t-distributed Stochastic Neighbor Embedding (planned)

## 📈 Advanced Analytics

### Statistical Analysis
- **Hypothesis Testing** - T-tests, ANOVA, correlation tests
- **Confidence Intervals** - Various confidence levels
- **Normality Testing** - Shapiro-Wilk, Q-Q plots
- **Outlier Detection** - Multiple methods (IQR, Z-score, Isolation Forest)

### Pattern Discovery
- **Clustering Analysis** - Unsupervised pattern recognition
- **Association Mining** - Correlation and relationship discovery
- **Anomaly Detection** - Advanced outlier and anomaly identification
- **Temporal Patterns** - Time series analysis and forecasting

### Network Analysis
- **Relationship Networks** - Technique-culture relationships
- **Community Detection** - Finding clusters in networks
- **Centrality Analysis** - Identifying important nodes
- **Temporal Evolution** - How relationships change over time

## 🌐 API Endpoints

### Dataset Endpoints
- `GET /api/v1/dataset` - Get dataset records
- `POST /api/v1/dataset/filter` - Filter dataset with complex criteria
- `GET /api/v1/dataset/{id}` - Get specific record
- `GET /api/v1/dataset/search` - Search dataset
- `GET /api/v1/dataset/export/csv` - Export dataset as CSV

### Analysis Endpoints
- `GET /api/v1/musical-analysis` - Get musical analysis data
- `GET /api/v1/ml-features` - Get ML features dataset
- `GET /api/v1/stats` - Get dataset statistics
- `GET /api/v1/techniques` - Get unique techniques
- `GET /api/v1/cultural-origins` - Get cultural origins

### Utility Endpoints
- `GET /` - API information
- `GET /health` - Health check
- `GET /docs` - API documentation
- `GET /redoc` - Alternative API documentation

## 🎨 Customization

### Styling
The application uses custom CSS for Thai Jazz theming:
- Thai gold and red color schemes
- Jazz blue accents
- Responsive design for mobile and desktop

### Adding New Pages
1. Create a new Python file in `/pages/`
2. Follow the pattern of existing pages
3. Import and register in `app.py`

### Extending the API
1. Add new endpoints in `api_server.py`
2. Create appropriate Pydantic models
3. Implement data processing logic
4. Add error handling

## 🔍 Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed
```bash
pip install -r requirements.txt --upgrade
```

2. **Port Conflicts**: Change ports if defaults are in use
```bash
# For Streamlit
streamlit run app.py --server.port 8502

# For API
python api_server.py  # Set PORT=8001 in environment
```

3. **Data File Issues**: Check if data files exist in the current directory
```bash
ls -la *.csv *.json
```

4. **Memory Issues**: For large datasets, increase memory limits or reduce sample sizes

### Performance Optimization
- Use data caching with `@st.cache_data` decorator
- Implement pagination for large datasets
- Consider using database backends for production

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is part of the GenSpark documentation repository and follows the repository's licensing terms.

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the API documentation at `/docs`
3. Check the GitHub repository issues

---

**🎵 Happy analyzing the beautiful fusion of Thai traditional music and jazz! 🎷**