# Thai-Jazz Fusion Dataset Annotations

## Dataset Overview
- **Source**: Jazz Orchestra Portraits of Thailand (PhD Thesis by Tanarat Chaichana, 2022)
- **Total Notes**: 106
- **Created**: 2025-11-28T12:28:50.107907

## Field Descriptions

### Note Structure Fields
- **note_id**: Unique identifier for each note
- **pitch**: Musical pitch (C, D, E, F#, G, A, B, etc.)
- **duration**: Note duration in beats (0.33, 0.5, 0.75, 1.0, 1.5)
- **timing**: Temporal position within the phrase (0, 0.5, 1.0, etc.)
- **dynamics**: Loudness level (p=soft, mp=medium-soft, mf=medium-loud, f=loud)

### Metadata Fields
- **tempo**: BPM (72=traditional Thai, 88-120=jazz)
- **key_signature**: Thai mode or jazz scale
- **time_signature**: Meter (4/4, 3/4, etc.)
- **instrument**: Primary instrument (ranad, saxophone, jazz_orchestra, etc.)

### Categorization Fields
- **category**: Fusion type
  - traditional_dominant: Primarily Thai elements
  - jazz_dominant: Primarily jazz elements  
  - balanced_fusion: Equal Thai and jazz components
- **note_type**: Originality
  - original: Traditional or pure jazz
  - adapted: Modified for fusion

### Cultural Context Fields
- **cultural_context**: Description of musical/cultural origin
- **fusion_characteristics**: How Thai and jazz elements are combined
- **thai_element**: Specific Thai musical element
- **jazz_element**: Specific jazz musical element
- **rhythmic_pattern**: Associated rhythmic pattern

### Source Fields
- **source_chapter**: Thesis chapter (Chapter 3, 4, 5, 6, or 7)
- **source_page**: Page number in thesis

## Usage Guidelines

### For Machine Learning Models
1. **Classification**: Use 'category' field for fusion type classification
2. **Generation**: Use pitch, duration, dynamics for music generation
3. **Analysis**: Use cultural context fields for cultural analysis

### Data Quality Notes
- All pitches use Western notation for consistency
- Durations are in beats (quarter note = 1.0)
- Cultural contexts preserve Thai musical terminology
- Source citations enable verification

## Category Distribution
- Traditional-dominant: 40 notes
- Jazz-dominant: 36 notes  
- Balanced fusion: 30 notes
