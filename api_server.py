#!/usr/bin/env python3
"""
Thai Jazz Music Analysis - REST API Server
FastAPI-based REST API for dataset access and Thai Jazz analysis
"""

from fastapi import FastAPI, HTTPException, Query, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
import pandas as pd
import json
import os
from typing import Optional, List, Dict, Any
from pydantic import BaseModel
import uvicorn
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Thai Jazz Music Analysis API",
    description="REST API for accessing Thai Jazz musical analysis datasets and insights",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class DatasetResponse(BaseModel):
    data: List[Dict[str, Any]]
    total_records: int
    page: int
    per_page: int
    columns: List[str]

class DatasetStats(BaseModel):
    total_records: int
    columns: List[str]
    numerical_columns: List[str]
    categorical_columns: List[str]
    date_created: str

class FilterRequest(BaseModel):
    technique: Optional[List[str]] = None
    cultural_origin: Optional[List[str]] = None
    complexity: Optional[List[str]] = None
    year_range: Optional[List[int]] = None
    tempo_range: Optional[List[int]] = None
    limit: Optional[int] = 100

class MusicAnalysisResponse(BaseModel):
    techniques: List[Dict[str, Any]]
    instruments: List[Dict[str, Any]]
    analysis: Dict[str, Any]

class MLFeaturesResponse(BaseModel):
    features: List[Dict[str, Any]]
    feature_names: List[str]
    feature_count: int

# Global data storage
dataset_cache = {}
musical_analysis_cache = {}
ml_features_cache = {}

def load_dataset():
    """Load the main dataset"""
    try:
        if 'main' not in dataset_cache:
            df = pd.read_csv('thai_jazz_dataset.csv')
            dataset_cache['main'] = df
            logger.info(f"Loaded dataset with {len(df)} records")
        return dataset_cache['main']
    except FileNotFoundError:
        logger.error("thai_jazz_dataset.csv not found")
        return create_sample_dataset()

def load_musical_analysis():
    """Load musical analysis data"""
    try:
        if 'analysis' not in musical_analysis_cache:
            with open('musical_analysis.json', 'r', encoding='utf-8') as f:
                musical_analysis_cache['analysis'] = json.load(f)
            logger.info("Loaded musical analysis data")
        return musical_analysis_cache['analysis']
    except FileNotFoundError:
        logger.error("musical_analysis.json not found")
        return create_sample_musical_analysis()

def load_ml_features():
    """Load ML features dataset"""
    try:
        if 'features' not in ml_features_cache:
            df = pd.read_csv('thai_jazz_ml_features.csv')
            ml_features_cache['features'] = df
            logger.info(f"Loaded ML features with {len(df)} records")
        return ml_features_cache['features']
    except FileNotFoundError:
        logger.error("thai_jazz_ml_features.csv not found")
        return create_sample_ml_features()

def create_sample_dataset():
    """Create sample dataset for demonstration"""
    import numpy as np
    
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
    np.random.seed(42)
    
    data = {
        'id': list(range(n_samples)),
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
        'created_at': [datetime.now().isoformat() for _ in range(n_samples)]
    }
    
    df = pd.DataFrame(data)
    dataset_cache['main'] = df
    return df

def create_sample_musical_analysis():
    """Create sample musical analysis data"""
    analysis = {
        "techniques": [
            {"name": "Hybridization", "description": "Blending Thai traditional with jazz elements", "cultural_origin": "Thai-Jazz Fusion", "complexity": "High"},
            {"name": "Modal Jazz", "description": "Using modal scales in jazz context", "cultural_origin": "Contemporary Jazz", "complexity": "Medium"},
            {"name": "Khaen Integration", "description": "Incorporating traditional Thai khaen", "cultural_origin": "Traditional Thai", "complexity": "High"},
            {"name": "Saw Duang Fusion", "description": "Blending Thai fiddle with jazz", "cultural_origin": "Thai-Jazz Fusion", "complexity": "High"}
        ],
        "instruments": [
            {"name": "Khaen", "type": "Traditional Thai", "description": "Traditional mouth organ", "range": "2 octaves"},
            {"name": "Saw Duang", "type": "Traditional Thai", "description": "Thai two-string fiddle", "range": "2.5 octaves"},
            {"name": "Piano", "type": "Jazz", "description": "Standard jazz instrument", "range": "7 octaves"},
            {"name": "Saxophone", "type": "Jazz", "description": "Classic jazz instrument", "range": "2.5 octaves"}
        ],
        "analysis": {
            "fusion_patterns": ["Rhythmic fusion", "Harmonic blending", "Instrumental combination"],
            "cultural_elements": ["Thai pentatonic scales", "Jazz harmony", "Traditional rhythms"],
            "complexity_metrics": {"average": 6.5, "range": "3-10"}
        }
    }
    
    musical_analysis_cache['analysis'] = analysis
    return analysis

def create_sample_ml_features():
    """Create sample ML features dataset"""
    import numpy as np
    
    n_samples = 200
    np.random.seed(42)
    
    feature_names = [
        'technique_encoded', 'cultural_origin_encoded', 'complexity_encoded',
        'year_normalized', 'duration_normalized', 'tempo_normalized',
        'instrumentation_score', 'fusion_complexity'
    ]
    
    data = {
        'id': list(range(n_samples))
    }
    
    for feature in feature_names:
        data[feature] = np.random.uniform(0, 1, n_samples)
    
    df = pd.DataFrame(data)
    ml_features_cache['features'] = df
    return df

# API Endpoints

@app.get("/", response_model=Dict[str, str])
async def root():
    """Root endpoint with API information"""
    return {
        "name": "Thai Jazz Music Analysis API",
        "version": "1.0.0",
        "description": "REST API for Thai Jazz musical analysis datasets",
        "endpoints": {
            "dataset": "/api/v1/dataset",
            "musical_analysis": "/api/v1/musical-analysis",
            "ml_features": "/api/v1/ml-features",
            "stats": "/api/v1/stats",
            "docs": "/docs"
        },
        "status": "operational",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/v1/dataset", response_model=DatasetResponse)
async def get_dataset(
    page: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(50, ge=1, le=1000, description="Records per page"),
    technique: Optional[str] = Query(None, description="Filter by technique (comma-separated)"),
    cultural_origin: Optional[str] = Query(None, description="Filter by cultural origin (comma-separated)"),
    complexity: Optional[str] = Query(None, description="Filter by complexity (comma-separated)"),
    year_from: Optional[int] = Query(None, ge=1900, description="Filter by year from"),
    year_to: Optional[int] = Query(None, le=2030, description="Filter by year to")
):
    """Get Thai Jazz dataset with optional filtering"""
    
    try:
        df = load_dataset()
        
        # Apply filters
        if technique:
            techniques = technique.split(",")
            df = df[df['technique'].isin(techniques)]
        
        if cultural_origin:
            origins = cultural_origin.split(",")
            df = df[df['cultural_origin'].isin(origins)]
        
        if complexity:
            complexities = complexity.split(",")
            df = df[df['complexity'].isin(complexities)]
        
        if year_from:
            df = df[df['year'] >= year_from]
        
        if year_to:
            df = df[df['year'] <= year_to]
        
        # Pagination
        total_records = len(df)
        start_idx = (page - 1) * per_page
        end_idx = start_idx + per_page
        
        paginated_data = df.iloc[start_idx:end_idx]
        
        return DatasetResponse(
            data=paginated_data.to_dict('records'),
            total_records=total_records,
            page=page,
            per_page=per_page,
            columns=df.columns.tolist()
        )
        
    except Exception as e:
        logger.error(f"Error in get_dataset: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.post("/api/v1/dataset/filter")
async def filter_dataset(filter_request: FilterRequest):
    """Filter dataset with complex criteria"""
    
    try:
        df = load_dataset()
        
        # Apply filters
        if filter_request.technique:
            df = df[df['technique'].isin(filter_request.technique)]
        
        if filter_request.cultural_origin:
            df = df[df['cultural_origin'].isin(filter_request.cultural_origin)]
        
        if filter_request.complexity:
            df = df[df['complexity'].isin(filter_request.complexity)]
        
        if filter_request.year_range and len(filter_request.year_range) == 2:
            df = df[(df['year'] >= filter_request.year_range[0]) & (df['year'] <= filter_request.year_range[1])]
        
        if filter_request.tempo_range and len(filter_request.tempo_range) == 2:
            df = df[(df['tempo_bpm'] >= filter_request.tempo_range[0]) & (df['tempo_bpm'] <= filter_request.tempo_range[1])]
        
        # Apply limit
        if filter_request.limit and filter_request.limit > 0:
            df = df.head(filter_request.limit)
        
        return DatasetResponse(
            data=df.to_dict('records'),
            total_records=len(df),
            page=1,
            per_page=len(df),
            columns=df.columns.tolist()
        )
        
    except Exception as e:
        logger.error(f"Error in filter_dataset: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/dataset/{record_id}")
async def get_record(record_id: int):
    """Get a specific record by ID"""
    
    try:
        df = load_dataset()
        record = df[df['id'] == record_id]
        
        if record.empty:
            raise HTTPException(status_code=404, detail=f"Record with ID {record_id} not found")
        
        return record.to_dict('records')[0]
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_record: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/musical-analysis", response_model=MusicAnalysisResponse)
async def get_musical_analysis():
    """Get musical analysis data"""
    
    try:
        analysis = load_musical_analysis()
        return MusicAnalysisResponse(**analysis)
        
    except Exception as e:
        logger.error(f"Error in get_musical_analysis: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/ml-features", response_model=MLFeaturesResponse)
async def get_ml_features(
    limit: int = Query(100, ge=1, le=1000, description="Number of records to return"),
    feature_names: Optional[str] = Query(None, description="Comma-separated list of specific features to return")
):
    """Get ML features dataset"""
    
    try:
        df = load_ml_features()
        
        # Filter specific features if requested
        if feature_names:
            requested_features = feature_names.split(",")
            available_features = [col for col in requested_features if col in df.columns]
            if available_features:
                df = df[['id'] + available_features]
        
        # Apply limit
        df = df.head(limit)
        
        feature_names_list = [col for col in df.columns if col != 'id']
        
        return MLFeaturesResponse(
            features=df.to_dict('records'),
            feature_names=feature_names_list,
            feature_count=len(feature_names_list)
        )
        
    except Exception as e:
        logger.error(f"Error in get_ml_features: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/stats", response_model=DatasetStats)
async def get_dataset_stats():
    """Get dataset statistics"""
    
    try:
        df = load_dataset()
        
        numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        return DatasetStats(
            total_records=len(df),
            columns=df.columns.tolist(),
            numerical_columns=numerical_cols,
            categorical_columns=categorical_cols,
            date_created=datetime.now().isoformat()
        )
        
    except Exception as e:
        logger.error(f"Error in get_dataset_stats: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/techniques")
async def get_techniques():
    """Get list of unique techniques"""
    
    try:
        df = load_dataset()
        if 'technique' in df.columns:
            techniques = df['technique'].unique().tolist()
            return {"techniques": techniques, "count": len(techniques)}
        else:
            return {"techniques": [], "count": 0}
            
    except Exception as e:
        logger.error(f"Error in get_techniques: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/cultural-origins")
async def get_cultural_origins():
    """Get list of unique cultural origins"""
    
    try:
        df = load_dataset()
        if 'cultural_origin' in df.columns:
            origins = df['cultural_origin'].unique().tolist()
            return {"cultural_origins": origins, "count": len(origins)}
        else:
            return {"cultural_origins": [], "count": 0}
            
    except Exception as e:
        logger.error(f"Error in get_cultural_origins: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/search")
async def search_dataset(
    q: str = Query(..., description="Search query"),
    fields: Optional[str] = Query(None, description="Comma-separated list of fields to search in"),
    limit: int = Query(50, ge=1, le=500, description="Maximum number of results")
):
    """Search dataset with text query"""
    
    try:
        df = load_dataset()
        
        # Determine search fields
        if fields:
            search_fields = fields.split(",")
        else:
            # Search in all text columns
            search_fields = df.select_dtypes(include=['object']).columns.tolist()
        
        # Perform search
        mask = False
        for field in search_fields:
            if field in df.columns:
                mask |= df[field].str.contains(q, case=False, na=False)
        
        results = df[mask].head(limit)
        
        return {
            "query": q,
            "fields": search_fields,
            "results": results.to_dict('records'),
            "total_results": len(results),
            "total_possible": mask.sum()
        }
        
    except Exception as e:
        logger.error(f"Error in search_dataset: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/export/csv")
async def export_dataset_csv(
    background_tasks: BackgroundTasks,
    technique: Optional[str] = Query(None),
    cultural_origin: Optional[str] = Query(None),
    complexity: Optional[str] = Query(None)
):
    """Export dataset as CSV file"""
    
    try:
        df = load_dataset()
        
        # Apply filters
        if technique:
            techniques = technique.split(",")
            df = df[df['technique'].isin(techniques)]
        
        if cultural_origin:
            origins = cultural_origin.split(",")
            df = df[df['cultural_origin'].isin(origins)]
        
        if complexity:
            complexities = complexity.split(",")
            df = df[df['complexity'].isin(complexities)]
        
        # Create temporary file
        temp_file = f"temp_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        df.to_csv(temp_file, index=False)
        
        # Schedule file deletion
        def cleanup_file():
            try:
                os.remove(temp_file)
            except:
                pass
        
        background_tasks.add_task(cleanup_file)
        
        return FileResponse(
            temp_file,
            media_type="text/csv",
            filename="thai_jazz_dataset.csv"
        )
        
    except Exception as e:
        logger.error(f"Error in export_dataset_csv: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# Error handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"error": "Not Found", "message": "The requested resource was not found", "path": str(request.url)}
    )

@app.exception_handler(500)
async def internal_error_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": "Internal Server Error", "message": "An internal server error occurred"}
    )

# Startup and shutdown events
@app.on_event("startup")
async def startup_event():
    """Initialize data on startup"""
    logger.info("Starting Thai Jazz Music Analysis API...")
    
    # Preload data
    try:
        load_dataset()
        load_musical_analysis()
        load_ml_features()
        logger.info("Data preloaded successfully")
    except Exception as e:
        logger.error(f"Error preloading data: {str(e)}")

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("Shutting down Thai Jazz Music Analysis API...")

# Main execution
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)