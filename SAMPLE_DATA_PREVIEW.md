# Thai-Jazz ML Dataset - Sample Data Preview

## Sample Notes (First 10 from Dataset)

| note_id | pitch | duration | timing | dynamics | tempo | key_signature | instrument | category | source_chapter | note_type | cultural_context |
|---------|-------|----------|--------|----------|-------|---------------|------------|----------|----------------|-----------|------------------|
| thai_traditional_0_0 | C | 1.0 | 0.0 | mf | 72 | LAI_TEAY_KLONG | ranad | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_0_1 | D | 0.5 | 0.5 | p | 72 | LAI_TEAY_KLONG | ranad | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_0_2 | E | 0.5 | 1.0 | p | 72 | LAI_TEAY_KLONG | ranad | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_0_3 | F# | 0.5 | 1.5 | p | 72 | LAI_TEAY_KLONG | ranad | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_1_0 | C | 1.0 | 0.0 | mf | 72 | LAI_THANG_YAO | ranad | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_1_1 | D | 0.5 | 0.5 | p | 72 | LAI_THANG_YAO | ranad | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_1_2 | E | 0.5 | 1.0 | p | 72 | LAI_THANG_YAO | ranad | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_1_3 | F | 0.5 | 1.5 | p | 72 | LAI_THANG_YAO | ranad | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_2_0 | C | 1.0 | 0.0 | mf | 72 | LAI_THANG_SAN | pi_nai | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |
| thai_traditional_2_1 | D | 0.5 | 0.5 | p | 72 | LAI_THANG_SAN | pi_nai | traditional_dominant | Chapter 3 | original | Traditional Thai classical music |

## Fusion Examples

### Balanced Fusion Sample
```json
{
  "note_id": "fusion_0_0",
  "pitch": "C",
  "duration": 0.75,
  "timing": 0.0,
  "dynamics": "mf",
  "tempo": 96,
  "key_signature": "LAI_TEAY_KLONG_MAJOR",
  "instrument": "jazz_orchestra",
  "category": "balanced_fusion",
  "source_chapter": "Chapter 7",
  "source_page": 400,
  "note_type": "adapted",
  "cultural_context": "Thai-Jazz fusion in Buang-Suang",
  "fusion_characteristics": "Thai LAI_TEAY_KLONG mode with jazz MAJOR harmony",
  "thai_element": "LAI_TEAY_KLONG",
  "jazz_element": "MAJOR",
  "rhythmic_pattern": "SWING_PATTERN"
}
```

### Jazz-Dominant Sample
```json
{
  "note_id": "jazz_bebop_0_0",
  "pitch": "C",
  "duration": 0.5,
  "timing": 0.0,
  "dynamics": "mf",
  "tempo": 120,
  "key_signature": "MAJOR",
  "instrument": "saxophone",
  "category": "jazz_dominant",
  "source_chapter": "Chapter 7",
  "source_page": 320,
  "note_type": "original",
  "cultural_context": "Modern jazz improvisation",
  "fusion_characteristics": "Pure jazz bebop language",
  "thai_element": null,
  "jazz_element": "Bebop improvisation",
  "rhythmic_pattern": "SWING_PATTERN"
}
```

## Quick Statistics

- **Total Notes**: 106
- **Traditional-dominant**: 40 notes (37.7%)
- **Jazz-dominant**: 36 notes (34.0%) 
- **Balanced fusion**: 30 notes (28.3%)

## Thai 7-Tone System Examples

### LAI_TEAY_KLONG Mode
- Pitches: C, D, E, F#, G, A, B
- Used in: Traditional Thai classical music
- Character: Sacred, ceremonial

### LAI_SE Mode  
- Pitches: C, D, Eb, F, G, A, Bb
- Used in: Khaen performance
- Character: Folk, earthy

### LAI_YAI Mode
- Pitches: C, D, E, F#, G#, A, B  
- Used in: Major mode for khaen
- Character: Bright, expansive

## Jazz Scale Examples

### MAJOR Scale
- Pitches: C, D, E, F, G, A, B
- Used in: Traditional jazz harmony
- Character: Stable, resolved

### DORIAN Mode
- Pitches: C, D, Eb, F, G, A, Bb
- Used in: Modal jazz, minor improvisation
- Character: Sophisticated, modern

### ALTERED Scale
- Pitches: C, Db, Eb, E, Gb, Ab, Bb
- Used in: Advanced jazz harmony
- Character: Tense, contemporary

## Rhythmic Patterns

### Traditional Thai
- **CHAN_SLOW**: [2, 2, 1, 1, 2, 2] - Slow ceremonial tempo
- **CHING_PATTERN**: [0.5, 0.5, 1, 0.5, 0.5, 1] - Cymbal patterns
- **NATHAP_PROPKAI**: [1, 0.5, 0.5, 1, 0.5, 0.5, 1] - Complex cycles

### Jazz
- **SWING_PATTERN**: [0.67, 0.33, 1, 0.67, 0.33, 1] - Swing feel
- **CHAN_MEDIUM**: [1, 1, 0.5, 0.5, 1, 1] - Medium tempo

## Cultural Context Examples

### Pure Traditional
> "Traditional Thai classical music - Luk khong principal melody in LAI_TEAY_KLONG mode"

### Jazz Interpretation  
> "Modern jazz improvisation - Bebop vocabulary with swing feel at 120 BPM"

### Fusion Approach
> "Thai-Jazz fusion in Buang-Suang - LAI_TEAY_KLONG mode with jazz MAJOR harmony"

## Source Attribution

All notes include specific source citations:
- **Chapter 3**: Traditional Thai music theory (pages 45-65)
- **Chapter 7**: Jazz orchestra compositions (pages 320-430)

Example: `source_chapter: "Chapter 3", source_page: 45`

This enables verification against the original thesis document.