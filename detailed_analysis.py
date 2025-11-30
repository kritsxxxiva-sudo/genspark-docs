#!/usr/bin/env python3
"""
Detailed musical analysis of the Thai-Jazz dissertation
"""

import json
import re

# Read the extracted text file
def read_text_file():
    try:
        with open('/home/user/webapp/dissertation_extract.txt', 'r', encoding='utf-8') as f:
            return f.read()
    except UnicodeDecodeError:
        with open('/home/user/webapp/dissertation_extract.txt', 'r', encoding='latin-1') as f:
            return f.read()

# Extract musical patterns
def extract_musical_patterns(text):
    patterns = {
        'thai_elements': [],
        'jazz_elements': [],
        'compositional_techniques': [],
        'musical_examples': [],
        'scales': [],
        'rhythms': [],
        'harmony': [],
        'instruments': []
    }
    
    # Thai musical elements
    thai_terms = [
        'LAI', 'lai', 'luk khong', 'luk tok', 'luk thao', 'luk lo', 'luk kut',
        'thang plien', 'thang kro', 'thang dio', 'thang ranad',
        'nathap', 'ching', 'chan', 'thao', 'sabat', 'kro', 'plae thamnong',
        'jangwa', 'luk mot', 'Dontri Thai Doem', 'Dontri Isan Nuea',
        'Dontri Paktai', 'Dontri Paknuea', 'ranad', 'pi nai', 'khaen',
        'phin', 'pong lang', 'klong hang', 'khap saw', 'salo pin'
    ]
    
    # Jazz elements
    jazz_terms = [
        'jazz orchestra', 'big band', 'bebop', 'swing', 'improvisation',
        'modal jazz', 'chord progressions', 'harmony', 'blue note',
        'polyphonic stratification', 'call and response', 'syncopation',
        'swing feel', 'extended chords', 'altered chords'
    ]
    
    # Extract specific patterns
    for term in thai_terms:
        matches = re.findall(rf'([^\.\n]{{0,100}}{term}[^\.\n]{{0,100}})', text, re.IGNORECASE)
        patterns['thai_elements'].extend(matches)
    
    for term in jazz_terms:
        matches = re.findall(rf'([^\.\n]{{0,100}}{term}[^\.\n]{{0,100}})', text, re.IGNORECASE)
        patterns['jazz_elements'].extend(matches)
    
    # Extract musical examples (Figures)
    figure_matches = re.findall(r'(Figure \d+[^\n]*)', text)
    patterns['musical_examples'] = figure_matches
    
    # Extract scales and modes
    scale_patterns = [
        'Lai thang yao', 'Lai thang san', 'Lai se', 'Lai yai', 'Lai Ka Ten Kon',
        'modal', 'Phrygian', 'mode'
    ]
    
    for scale in scale_patterns:
        matches = re.findall(rf'([^\.\n]{{0,80}}{scale}[^\.\n]{{0,80}})', text, re.IGNORECASE)
        patterns['scales'].extend(matches)
    
    # Extract rhythm patterns
    rhythm_terms = [
        'rhythmic pattern', 'rhythm', 'meter', 'tempo', 'tresillos',
        'three-stroke', 'tumbao', 'syncopation', 'swing'
    ]
    
    for rhythm in rhythm_terms:
        matches = re.findall(rf'([^\.\n]{{0,80}}{rhythm}[^\.\n]{{0,80}})', text, re.IGNORECASE)
        patterns['rhythms'].extend(matches)
    
    # Extract specific compositional techniques
    techniques = [
        'augmentation', 'diminution', 'melodic variation', 'embellishment',
        'call and response', 'theme and variation', 'transcription'
    ]
    
    for technique in techniques:
        matches = re.findall(rf'([^\.\n]{{0,80}}{technique}[^\.\n]{{0,80}})', text, re.IGNORECASE)
        patterns['compositional_techniques'].extend(matches)
    
    # Extract instrument information
    instruments = [
        'ranad', 'pi nai', 'khaen', 'phin', 'pong lang', 'klong hang',
        'salo', 'sueng', 'pi jum', 'bansuri', 'tabla', 'sitar'
    ]
    
    for instrument in instruments:
        matches = re.findall(rf'([^\.\n]{{0,80}}{instrument}[^\.\n]{{0,80}})', text, re.IGNORECASE)
        patterns['instruments'].extend(matches)
    
    return patterns

# Create detailed analysis
def create_analysis():
    text = read_text_file()
    patterns = extract_musical_patterns(text)
    
    analysis = {
        'traditional_thai_music': {
            'scales_and_modes': {
                'LAI System': 'Modal system similar to Western modes but with Thai characteristics',
                'Lai thang yao': 'Long path mode',
                'Lai thang san': 'Short path mode', 
                'Lai se': 'Mode used in khaen performance',
                'Lai yai': 'Major mode for khaen performance'
            },
            'melodic_elements': {
                'Luk khong': 'Principal melody line serving as foundation',
                'Luk tok': 'Target pitches used to create melodic phrases',
                'Luk thao': 'Sustained pitches for continuity',
                'Thai Melodic Patterns': 'Characteristic melodic lines in lyrical compositions'
            },
            'rhythmic_elements': {
                'Nathap': 'Rhythmic cycles in Thai music',
                'Chan': 'Tempo levels appropriate for different styles',
                'Ching patterns': 'Rhythmic patterns of the ching (cymbals)',
                'Nathap propkai': 'Advanced rhythmic patterns',
                'Nathap song mai': 'Two-level rhythmic patterns'
            },
            'compositional_techniques': {
                'Thang plien': 'Melodic variation techniques',
                'Thang kro': 'Two-note tremolo technique',
                'Luk lo luk kut': 'Call and response technique',
                'Sabat': 'Three grace notes',
                'Augmentation and diminution': 'Expanding and reducing musical material'
            }
        },
        'modern_jazz_elements': {
            'harmony': {
                'Contemporary jazz harmonies': 'Modern jazz chord progressions',
                'Extended chords': '9th, 11th, 13th chords',
                'Altered chords': 'Chords with modified notes',
                'Modal jazz': 'Modal approach to improvisation and composition'
            },
            'compositional_techniques': {
                'Bebop language': 'Bebop vocabulary and phrases',
                'Polyphonic stratification': 'Layering multiple melodic lines',
                'Call and response': 'Antiphonal techniques',
                'Syncopation': 'Rhythmic displacement',
                'Swing feel': 'Characteristic jazz rhythmic feel'
            },
            'improvisation': {
                'Modal improvisation': 'Improvisation based on modes',
                'Bebop improvisation': 'Complex bebop line improvisation',
                'Swing improvisation': 'Improvisation with swing feel'
            }
        },
        'cross_cultural_fusion': {
            'methodologies': {
                'Transcription and analysis': 'Thai music transcribed and analyzed from jazz perspective',
                'Jazz interpretation': 'Thai elements interpreted through jazz harmony',
                'Prototype composition': 'Small ensemble works as prototypes',
                'Orchestration': 'Expansion to full jazz orchestra'
            },
            'techniques': {
                'Melodic adaptation': 'Thai melodies adapted to jazz contexts',
                'Rhythmic transformation': 'Thai rhythms transformed for jazz ensemble',
                'Harmonic integration': 'Thai elements integrated with jazz harmony',
                'Textural layering': 'Combining Thai and jazz textures'
            }
        },
        'machine_learning_applications': {
            'pattern_analysis': {
                'Melodic pattern recognition': 'AI recognition of Thai melodic patterns',
                'Rhythmic pattern extraction': 'AI extraction of Thai rhythmic cycles',
                'Harmonic analysis': 'AI analysis of jazz harmony integration',
                'Cross-cultural pattern matching': 'AI matching of compatible elements'
            },
            'music_generation': {
                'Style transfer': 'AI transfer of Thai style to jazz context',
                'Hybrid composition': 'AI generation of Thai-jazz hybrid pieces',
                'Automatic transcription': 'AI transcription of Thai performances',
                'Cultural feature extraction': 'AI extraction of cultural musical features'
            }
        },
        'application_examples': {
            'original_compositions': {
                '"Buang-Suang" (Deity Worship)': 'Ritual music for jazz orchestra',
                '"Phuen Ban" (Village Song)': 'Big band inspired by Thai melodies',
                '"Samniang Jin" (Porcelain)': 'Contemporary jazz with Thai-Chinese elements',
                '"Patchim" (Epilogue)': 'Farewell music inspired by Thai classical works',
                '"Mekong" (River of Souls)': 'Inspired by Isan khaen music',
                '"Singora" (Dance of Kinnari)': 'Inspired by southern Thai nora',
                '"Wiang Haeng" (The Northern Rhapsody)': 'Inspired by northern Thai khap saw'
            },
            'specific_techniques': {
                'Direct quotation': 'Direct quotes from Thai melodies',
                'Motivic transformation': 'Transformation of Thai motives',
                'Stylistic allusion': 'Subtle references to Thai styles',
                'Cultural embedding': 'Embedding Thai cultural elements'
            }
        }
    }
    
    return analysis

if __name__ == "__main__":
    analysis = create_analysis()
    
    # Save the analysis
    with open('/home/user/webapp/detailed_musical_analysis.json', 'w', encoding='utf-8') as f:
        json.dump(analysis, f, ensure_ascii=False, indent=2)
    
    print("Detailed musical analysis saved to detailed_musical_analysis.json")