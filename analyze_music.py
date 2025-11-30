#!/usr/bin/env python3
import re
import json

def extract_musical_content():
    # Read the extracted text
    with open('dissertation_extract.txt', 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Find musical notation patterns, scales, and theoretical concepts
    musical_patterns = {
        'thai_scales': [],
        'jazz_harmony': [],
        'cross_cultural': [],
        'ml_applications': [],
        'examples': []
    }
    
    # Extract Thai musical terms and concepts
    thai_terms = [
        'lai', 'thao', 'luk khong', 'luk tok', 'nathap', 'chan', 'ching', 'mong',
        'ranad', 'pi nai', 'thang', 'khap saw', 'salo pin', 'dontri thai doem',
        'dontri isan nuea', 'dontri paktai', 'dontri paknuea'
    ]
    
    # Extract jazz terms
    jazz_terms = [
        'jazz orchestra', 'big band', 'bebop', 'swing', 'improvisation', 'harmony',
        'chord progression', 'modal', 'blue note', 'syncopation', 'polyphonic'
    ]
    
    # Find references to musical notation
    for term in thai_terms:
        matches = re.findall(f'{term}.*?[.\n]', content, re.IGNORECASE)
        if matches:
            musical_patterns['thai_scales'].extend(matches[:3])  # Limit to first 3 matches
    
    # Find jazz harmony references
    for term in jazz_terms:
        matches = re.findall(f'{term}.*?[.\n]', content, re.IGNORECASE)
        if matches:
            musical_patterns['jazz_harmony'].extend(matches[:3])
    
    # Extract specific musical examples mentioned in figures
    figure_examples = re.findall(r'Figure \d+.*?[.\n]', content)
    musical_patterns['examples'].extend(figure_examples[:10])
    
    return musical_patterns

# Extract the content
patterns = extract_musical_content()

# Save the analysis
with open('musical_analysis.json', 'w', encoding='utf-8') as file:
    json.dump(patterns, file, indent=2, ensure_ascii=False)

print("Musical analysis extracted and saved to musical_analysis.json")

# Print summary
print("\n=== THAI MUSIC ELEMENTS ===")
for item in patterns['thai_scales'][:5]:
    print(f"- {item.strip()}")

print("\n=== JAZZ ELEMENTS ===")
for item in patterns['jazz_harmony'][:5]:
    print(f"- {item.strip()}")

print("\n=== MUSICAL EXAMPLES ===")
for item in patterns['examples'][:3]:
    print(f"- {item.strip()}")