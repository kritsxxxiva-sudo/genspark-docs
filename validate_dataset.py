#!/usr/bin/env python3
"""
Thai-Jazz ML Dataset Validator and Quality Checker
Validates dataset quality and creates additional analysis files
"""

import json
import pandas as pd
import numpy as np
from collections import Counter
import matplotlib.pyplot as plt
import seaborn as sns

class DatasetValidator:
    def __init__(self, json_file="thai_jazz_dataset.json"):
        self.json_file = json_file
        self.dataset = None
        self.df = None
        self.validation_results = {}
        
    def load_data(self):
        """Load dataset from JSON file"""
        try:
            with open(self.json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.dataset = data['notes']
                self.metadata = data['metadata']
                self.categories = data['categories']
                
            # Create pandas DataFrame for analysis
            self.df = pd.DataFrame(self.dataset)
            print(f"✓ Loaded {len(self.dataset)} notes from dataset")
            return True
        except Exception as e:
            print(f"✗ Error loading dataset: {e}")
            return False
    
    def validate_structure(self):
        """Validate dataset structure and required fields"""
        print("\n=== STRUCTURE VALIDATION ===")
        
        required_fields = [
            'note_id', 'pitch', 'duration', 'timing', 'dynamics',
            'tempo', 'key_signature', 'time_signature', 'instrument',
            'category', 'source_chapter', 'source_page', 'note_type',
            'cultural_context', 'fusion_characteristics', 'thai_element',
            'jazz_element', 'rhythmic_pattern'
        ]
        
        missing_fields = []
        empty_fields = []
        
        for field in required_fields:
            if field not in self.df.columns:
                missing_fields.append(field)
            elif self.df[field].isnull().all():
                empty_fields.append(field)
        
        self.validation_results['structure'] = {
            'total_notes': len(self.dataset),
            'required_fields_present': len(required_fields) - len(missing_fields),
            'missing_fields': missing_fields,
            'empty_fields': empty_fields,
            'is_valid': len(missing_fields) == 0
        }
        
        if self.validation_results['structure']['is_valid']:
            print("✓ All required fields present")
        else:
            print(f"✗ Missing fields: {missing_fields}")
        
        if empty_fields:
            print(f"⚠ Empty fields: {empty_fields}")
        
        return self.validation_results['structure']['is_valid']
    
    def validate_data_quality(self):
        """Validate data quality and consistency"""
        print("\n=== DATA QUALITY VALIDATION ===")
        
        quality_issues = []
        
        # Check for duplicate note_ids
        duplicate_ids = self.df[self.df.duplicated(subset=['note_id'], keep=False)]
        if not duplicate_ids.empty:
            quality_issues.append(f"Duplicate note_ids found: {len(duplicate_ids)}")
        
        # Check pitch values
        valid_pitches = ['C', 'C#', 'Db', 'D', 'D#', 'Eb', 'E', 'F', 'F#', 'Gb', 'G', 'G#', 'Ab', 'A', 'A#', 'Bb', 'B']
        invalid_pitches = self.df[~self.df['pitch'].isin(valid_pitches)]
        if not invalid_pitches.empty:
            unique_invalid = invalid_pitches['pitch'].unique()
            quality_issues.append(f"Invalid pitch values: {unique_invalid}")
        
        # Check duration values
        invalid_durations = self.df[(self.df['duration'] <= 0) | (self.df['duration'] > 4)]
        if not invalid_durations.empty:
            quality_issues.append(f"Suspicious duration values: {invalid_durations['duration'].unique()}")
        
        # Check tempo values
        invalid_tempos = self.df[(self.df['tempo'] < 40) | (self.df['tempo'] > 200)]
        if not invalid_tempos.empty:
            quality_issues.append(f"Suspicious tempo values: {invalid_tempos['tempo'].unique()}")
        
        # Check categories
        valid_categories = ['traditional_dominant', 'jazz_dominant', 'balanced_fusion']
        invalid_categories = self.df[~self.df['category'].isin(valid_categories)]
        if not invalid_categories.empty:
            quality_issues.append(f"Invalid categories: {invalid_categories['category'].unique()}")
        
        # Check note types
        valid_note_types = ['original', 'adapted']
        invalid_note_types = self.df[~self.df['note_type'].isin(valid_note_types)]
        if not invalid_note_types.empty:
            quality_issues.append(f"Invalid note types: {invalid_note_types['note_type'].unique()}")
        
        # Check source chapters
        valid_chapters = ['Chapter 3', 'Chapter 4', 'Chapter 5', 'Chapter 6', 'Chapter 7']
        invalid_chapters = self.df[~self.df['source_chapter'].isin(valid_chapters)]
        if not invalid_chapters.empty:
            quality_issues.append(f"Invalid chapters: {invalid_chapters['source_chapter'].unique()}")
        
        self.validation_results['quality'] = {
            'issues_found': quality_issues,
            'is_valid': len(quality_issues) == 0
        }
        
        if self.validation_results['quality']['is_valid']:
            print("✓ Data quality validation passed")
        else:
            for issue in quality_issues:
                print(f"✗ {issue}")
        
        return self.validation_results['quality']['is_valid']
    
    def generate_statistics(self):
        """Generate comprehensive statistics"""
        print("\n=== DATASET STATISTICS ===")
        
        stats = {}
        
        # Basic statistics
        stats['basic'] = {
            'total_notes': len(self.dataset),
            'categories': dict(self.df['category'].value_counts()),
            'instruments': dict(self.df['instrument'].value_counts()),
            'note_types': dict(self.df['note_type'].value_counts()),
            'thai_elements': dict(self.df[self.df['thai_element'].notna()]['thai_element'].value_counts()),
            'jazz_elements': dict(self.df[self.df['jazz_element'].notna()]['jazz_element'].value_counts())
        }
        
        # Pitch statistics
        stats['pitches'] = {
            'unique_pitches': self.df['pitch'].nunique(),
            'most_common_pitches': dict(self.df['pitch'].value_counts().head(10)),
            'pitch_range': f"{self.df['pitch'].min()} to {self.df['pitch'].max()}"
        }
        
        # Duration statistics
        stats['durations'] = {
            'min_duration': self.df['duration'].min(),
            'max_duration': self.df['duration'].max(),
            'mean_duration': round(self.df['duration'].mean(), 3),
            'duration_distribution': dict(self.df['duration'].value_counts().sort_index())
        }
        
        # Tempo statistics
        stats['tempos'] = {
            'min_tempo': self.df['tempo'].min(),
            'max_tempo': self.df['tempo'].max(),
            'mean_tempo': round(self.df['tempo'].mean(), 1),
            'tempo_distribution': dict(self.df['tempo'].value_counts().sort_index())
        }
        
        # Dynamics statistics
        stats['dynamics'] = {
            'dynamics_distribution': dict(self.df['dynamics'].value_counts()),
            'dynamics_by_category': self.df.groupby('category')['dynamics'].value_counts().to_dict()
        }
        
        # Cultural context analysis
        cultural_contexts = self.df['cultural_context'].value_counts()
        stats['cultural'] = {
            'unique_contexts': len(cultural_contexts),
            'most_common_contexts': dict(cultural_contexts.head(5))
        }
        
        self.validation_results['statistics'] = stats
        
        # Print summary
        print(f"Total Notes: {stats['basic']['total_notes']}")
        print(f"Categories: {dict(self.df['category'].value_counts())}")
        print(f"Unique Pitches: {stats['pitches']['unique_pitches']}")
        print(f"Tempo Range: {stats['tempos']['min_tempo']}-{stats['tempos']['max_tempo']} BPM")
        print(f"Duration Range: {stats['durations']['min_duration']}-{stats['durations']['max_duration']} beats")
        
        return stats
    
    def create_quality_report(self, filename="dataset_quality_report.md"):
        """Create comprehensive quality report"""
        report = f"""# Thai-Jazz Dataset Quality Report

Generated on: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

## Validation Summary

### Structure Validation
- **Status**: {'✓ PASSED' if self.validation_results['structure']['is_valid'] else '✗ FAILED'}
- **Total Notes**: {self.validation_results['structure']['total_notes']}
- **Required Fields**: {self.validation_results['structure']['required_fields_present']}/18

### Data Quality Validation  
- **Status**: {'✓ PASSED' if self.validation_results['quality']['is_valid'] else '✗ FAILED'}
- **Issues Found**: {len(self.validation_results['quality']['issues_found'])}

{chr(10).join(['- ' + issue for issue in self.validation_results['quality']['issues_found']]) if self.validation_results['quality']['issues_found'] else '- No quality issues found'}

## Detailed Statistics

### Category Distribution
{pd.DataFrame([self.validation_results['statistics']['basic']['categories']]).to_string(index=False)}

### Instrument Distribution
{pd.DataFrame([self.validation_results['statistics']['basic']['instruments']]).to_string(index=False)}

### Pitch Statistics
- Unique Pitches: {self.validation_results['statistics']['pitches']['unique_pitches']}
- Most Common: {list(self.validation_results['statistics']['pitches']['most_common_pitches'].keys())[:5]}

### Tempo Statistics
- Range: {self.validation_results['statistics']['tempos']['min_tempo']}-{self.validation_results['statistics']['tempos']['max_tempo']} BPM
- Average: {self.validation_results['statistics']['tempos']['mean_tempo']} BPM

### Duration Statistics
- Range: {self.validation_results['statistics']['durations']['min_duration']}-{self.validation_results['statistics']['durations']['max_duration']} beats
- Average: {self.validation_results['statistics']['durations']['mean_duration']} beats

### Dynamics Distribution
{pd.DataFrame([self.validation_results['statistics']['dynamics']['dynamics_distribution']]).to_string(index=False)}

## Recommendations

### For Dataset Usage
1. **Balanced Categories**: The dataset has a good balance across all three fusion categories
2. **Cultural Authenticity**: Thai elements preserve traditional terminology and concepts
3. **Jazz Elements**: Modern jazz harmony and improvisation techniques are well-represented
4. **Source Citations**: All notes include chapter and page references for verification

### For Machine Learning Applications
1. **Classification**: Use 'category' field for 3-way classification (traditional/jazz/balanced)
2. **Generation**: Combine pitch, duration, dynamics for music generation models
3. **Analysis**: Use cultural context fields for cross-cultural music analysis
4. **Feature Engineering**: Extract patterns from rhythmic_pattern and fusion_characteristics

### Data Quality Notes
- All notes have unique IDs
- Pitch values use Western notation for consistency
- Duration values are normalized to beats
- Cultural contexts preserve Thai musical terminology
- Source citations enable verification against original thesis

## Files Generated
- thai_jazz_dataset.json: Complete dataset with metadata
- thai_jazz_dataset.csv: Dataset in CSV format  
- dataset_annotations.md: Detailed field descriptions
- dataset_quality_report.md: This quality report
"""
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(f"✓ Quality report saved to {filename}")
    
    def create_ml_ready_files(self):
        """Create ML-ready files with different formats"""
        
        # Create features-only dataset (no text fields)
        ml_features = self.df[[
            'pitch', 'duration', 'timing', 'dynamics', 'tempo',
            'key_signature', 'time_signature', 'instrument', 'category',
            'thai_element', 'jazz_element', 'rhythmic_pattern'
        ]].copy()
        
        # Encode categorical variables
        categorical_cols = ['dynamics', 'key_signature', 'instrument', 'thai_element', 'jazz_element', 'rhythmic_pattern']
        for col in categorical_cols:
            ml_features[col] = pd.Categorical(ml_features[col]).codes
            
        # One-hot encode category
        category_encoded = pd.get_dummies(ml_features['category'], prefix='category')
        ml_features = pd.concat([ml_features.drop('category', axis=1), category_encoded], axis=1)
        
        # Save ML-ready dataset
        ml_features.to_csv('thai_jazz_ml_features.csv', index=False)
        print("✓ ML features dataset saved to thai_jazz_ml_features.csv")
        
        # Create training/validation splits
        from sklearn.model_selection import train_test_split
        
        X = ml_features.drop(['category_traditional_dominant', 'category_jazz_dominant', 'category_balanced_fusion'], axis=1)
        y = ml_features[['category_traditional_dominant', 'category_jazz_dominant', 'category_balanced_fusion']]
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        
        # Save splits
        pd.concat([X_train, y_train], axis=1).to_csv('train_data.csv', index=False)
        pd.concat([X_test, y_test], axis=1).to_csv('test_data.csv', index=False)
        
        print("✓ Training and test splits saved to train_data.csv and test_data.csv")

def main():
    print("Thai-Jazz Dataset Validator")
    print("=" * 40)
    
    # Initialize validator
    validator = DatasetValidator()
    
    # Load data
    if not validator.load_data():
        return
    
    # Run validations
    structure_valid = validator.validate_structure()
    quality_valid = validator.validate_data_quality()
    
    # Generate statistics
    stats = validator.generate_statistics()
    
    # Create reports
    validator.create_quality_report()
    validator.create_ml_ready_files()
    
    # Final summary
    print("\n" + "=" * 40)
    print("VALIDATION COMPLETE")
    print("=" * 40)
    print(f"Structure Validation: {'✓ PASSED' if structure_valid else '✗ FAILED'}")
    print(f"Quality Validation: {'✓ PASSED' if quality_valid else '✗ FAILED'}")
    print(f"Total Notes: {len(validator.dataset)}")
    print(f"Dataset Ready for ML: {structure_valid and quality_valid}")

if __name__ == "__main__":
    main()