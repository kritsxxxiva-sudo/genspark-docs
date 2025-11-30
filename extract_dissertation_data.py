#!/usr/bin/env python3
"""
Data Extraction Script for Tanarat Chaichana's PhD Dissertation
"Jazz Orchestra Portraits of Thailand: Exploring Hybridizations of Thai Music Traditions with Jazz"

This script extracts structured data from the dissertation for machine learning dataset creation.
"""

import pdfplumber
import json
import re
import os
from typing import Dict, List, Optional
from dataclasses import dataclass
from pathlib import Path

@dataclass
class MusicalConcept:
    """Data class for musical concepts extracted from text"""
    concept: str
    category: str  # 'technique', 'cultural', 'theoretical', 'instrument'
    cultural_origin: str  # 'thai', 'jazz', 'western', 'hybrid'
    description: str
    page_reference: str

@dataclass 
class QAPair:
    """Data class for Question-Answer pairs"""
    question: str
    answer: str
    question_type: str  # 'what', 'how', 'why', 'when', 'where'
    topic: str
    difficulty: str  # 'beginner', 'intermediate', 'expert'
    page_reference: str

class DissertationDataExtractor:
    """Main class for extracting data from the dissertation PDF"""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.pdf = None
        self.metadata = {}
        self.table_of_contents = []
        self.chapters = {}
        self.musical_examples = []
        self.extracted_concepts = []
        self.qa_pairs = []
        
        # Define key terms for identification
        self.musical_terms = {
            'thai_traditional': [
                'piphat', 'khrueang sai', 'mahori', 'luk thung', 'mor lam',
                'dontrai isan', 'dontrai paktai', 'lam klawn', 'phleng choi',
                'ranat', 'khaen', 'phin', 'sueng', 'pi', 'taphon'
            ],
            'jazz': [
                'jazz orchestra', 'big band', 'swing', 'bebop', 'improvisation',
                'arrangement', 'orchestration', 'jazz harmony', 'blue notes',
                'rhythm section', 'solo', 'ensemble', 'chart'
            ],
            'hybridization': [
                'hybridization', 'fusion', 'cross-cultural', 'integration',
                'adaptation', 'transformation', 'synthesis', 'blending'
            ],
            'compositional': [
                'composition', 'arrangement', 'orchestration', 'harmony',
                'melody', 'rhythm', 'form', 'structure', 'texture'
            ]
        }
        
        # Question templates for Q&A generation
        self.question_templates = {
            'what': [
                "What is {concept}?",
                "What are the characteristics of {concept}?",
                "What role does {concept} play in {context}?"
            ],
            'how': [
                "How does {concept} work?",
                "How is {concept} implemented?",
                "How does {concept} relate to {other_concept}?"
            ],
            'why': [
                "Why is {concept} important?",
                "Why use {concept} in this context?",
                "Why does {concept} affect {outcome}?"
            ]
        }
        
    def open_pdf(self) -> bool:
        """Open and validate the PDF file"""
        try:
            self.pdf = pdfplumber.open(self.pdf_path)
            self.metadata = self.pdf.metadata
            print(f"✓ PDF opened successfully: {len(self.pdf.pages)} pages")
            return True
        except Exception as e:
            print(f"✗ Error opening PDF: {e}")
            return False
    
    def extract_table_of_contents(self) -> List[Dict]:
        """Extract table of contents (usually in first 10 pages)"""
        toc_entries = []
        
        # Look for table of contents in first 10 pages
        for page_num in range(min(10, len(self.pdf.pages))):
            page = self.pdf.pages[page_num]
            text = page.extract_text()
            
            if text:
                # Pattern for TOC entries: Chapter/Number...Page
                toc_pattern = re.compile(r'^(.*?)(\.{3,}|\s{2,})(\d+)$', re.MULTILINE)
                matches = toc_pattern.findall(text)
                
                for match in matches:
                    title = match[0].strip()
                    page_ref = match[2]
                    
                    # Filter for meaningful entries
                    if len(title) > 5 and title.isupper() and page_ref.isdigit():
                        toc_entries.append({
                            'title': title,
                            'page': int(page_ref),
                            'type': self._identify_toc_type(title)
                        })
        
        self.table_of_contents = toc_entries
        print(f"✓ Extracted {len(toc_entries)} TOC entries")
        return toc_entries
    
    def _identify_toc_type(self, title: str) -> str:
        """Identify the type of TOC entry"""
        title_upper = title.upper()
        
        if 'CHAPTER' in title_upper:
            return 'chapter'
        elif any(word in title_upper for word in ['FIGURE', 'TABLE', 'EXAMPLE']):
            return 'reference'
        elif any(word in title_upper for word in ['ABSTRACT', 'ACKNOWLEDGMENT', 'BIBLIOGRAPHY']):
            return 'front_matter'
        else:
            return 'section'
    
    def extract_chapter_structure(self) -> Dict:
        """Extract basic chapter structure"""
        chapters = {}
        
        # Look for chapter headings
        chapter_pattern = re.compile(r'(CHAPTER|Chapter)\s+(\d+)[\s:]*([A-Za-z\s\-]+)', re.IGNORECASE)
        
        for page_num in range(min(50, len(self.pdf.pages))):
            page = self.pdf.pages[page_num]
            text = page.extract_text()
            
            if text:
                matches = chapter_pattern.findall(text)
                for match in matches:
                    chapter_num = int(match[1])
                    chapter_title = match[2].strip()
                    
                    if chapter_num not in chapters:
                        chapters[chapter_num] = {
                            'number': chapter_num,
                            'title': chapter_title,
                            'start_page': page_num + 1,
                            'sections': []
                        }
        
        self.chapters = chapters
        print(f"✓ Identified {len(chapters)} chapters")
        return chapters
    
    def extract_musical_concepts(self, text: str, page_num: int) -> List[MusicalConcept]:
        """Extract musical concepts from text"""
        concepts = []
        
        # Check for Thai musical terms
        for term in self.musical_terms['thai_traditional']:
            if re.search(r'\b' + re.escape(term) + r'\b', text, re.IGNORECASE):
                concepts.append(MusicalConcept(
                    concept=term,
                    category='instrument/cultural',
                    cultural_origin='thai',
                    description=f'Thai traditional musical element: {term}',
                    page_reference=f'page_{page_num}'
                ))
        
        # Check for jazz terms
        for term in self.musical_terms['jazz']:
            if re.search(r'\b' + re.escape(term) + r'\b', text, re.IGNORECASE):
                concepts.append(MusicalConcept(
                    concept=term,
                    category='technique/style',
                    cultural_origin='jazz',
                    description=f'Jazz musical element: {term}',
                    page_reference=f'page_{page_num}'
                ))
        
        # Check for hybridization concepts
        for term in self.musical_terms['hybridization']:
            if re.search(r'\b' + re.escape(term) + r'\b', text, re.IGNORECASE):
                concepts.append(MusicalConcept(
                    concept=term,
                    category='methodology',
                    cultural_origin='hybrid',
                    description=f'Hybridization technique: {term}',
                    page_reference=f'page_{page_num}'
                ))
        
        return concepts
    
    def generate_qa_pairs(self, text: str, page_num: int) -> List[QAPair]:
        """Generate Q&A pairs from text content"""
        qa_pairs = []
        
        # Look for definitions or explanations
        definition_pattern = re.compile(r'(\w+(?:\s+\w+)*)\s+is\s+([^.]+)\.', re.IGNORECASE)
        matches = definition_pattern.findall(text)
        
        for match in matches:
            concept = match[0].strip()
            definition = match[1].strip()
            
            if len(concept) > 3 and len(definition) > 10:
                qa_pairs.append(QAPair(
                    question=f"What is {concept}?",
                    answer=f"{concept} is {definition}.",
                    question_type='what',
                    topic='definition',
                    difficulty='beginner',
                    page_reference=f'page_{page_num}'
                ))
        
        # Look for process descriptions
        process_pattern = re.compile(r'(\w+(?:\s+\w+)*)\s+(can be|is)\s+(achieved|created|developed|produced)\s+by\s+([^.]+)\.', re.IGNORECASE)
        matches = process_pattern.findall(text)
        
        for match in matches:
            concept = match[0].strip()
            process = match[3].strip()
            
            qa_pairs.append(QAPair(
                question=f"How is {concept} achieved?",
                answer=f"{concept} can be achieved by {process}.",
                question_type='how',
                topic='process',
                difficulty='intermediate',
                page_reference=f'page_{page_num}'
            ))
        
        return qa_pairs
    
    def extract_chapter_content(self, chapter_num: int, max_pages: int = 20) -> Dict:
        """Extract detailed content from a specific chapter"""
        if chapter_num not in self.chapters:
            return {}
        
        chapter_info = self.chapters[chapter_num]
        start_page = chapter_info['start_page'] - 1  # Convert to 0-based indexing
        
        chapter_content = {
            'chapter_number': chapter_num,
            'title': chapter_info['title'],
            'content': [],
            'musical_concepts': [],
            'qa_pairs': [],
            'musical_examples': []
        }
        
        # Extract content from chapter pages
        pages_to_process = min(max_pages, len(self.pdf.pages) - start_page)
        
        for i in range(pages_to_process):
            current_page = start_page + i
            if current_page >= len(self.pdf.pages):
                break
                
            page = self.pdf.pages[current_page]
            text = page.extract_text()
            
            if text:
                # Store raw text
                chapter_content['content'].append({
                    'page_number': current_page + 1,
                    'text': text[:1000]  # First 1000 characters
                })
                
                # Extract musical concepts
                concepts = self.extract_musical_concepts(text, current_page + 1)
                chapter_content['musical_concepts'].extend(concepts)
                
                # Generate Q&A pairs
                qa_pairs = self.generate_qa_pairs(text, current_page + 1)
                chapter_content['qa_pairs'].extend(qa_pairs)
                
                # Extract musical examples
                examples = self._extract_musical_examples(text, current_page + 1)
                chapter_content['musical_examples'].extend(examples)
        
        return chapter_content
    
    def _extract_musical_examples(self, text: str, page_num: int) -> List[Dict]:
        """Extract references to musical examples"""
        examples = []
        
        # Pattern for musical examples: "Figure X.X" or "Example X.X"
        example_pattern = re.compile(r'(Figure|Example|Ex\.)\s+(\d+(?:\.\d+)*)', re.IGNORECASE)
        matches = example_pattern.findall(text)
        
        for match in matches:
            example_type = match[0]
            example_num = match[1]
            
            examples.append({
                'type': example_type,
                'number': example_num,
                'page': page_num,
                'description': f'{example_type} {example_num} referenced'
            })
        
        return examples
    
    def save_extracted_data(self, output_dir: str):
        """Save all extracted data to files"""
        os.makedirs(output_dir, exist_ok=True)
        
        # Save metadata
        metadata_file = os.path.join(output_dir, 'metadata.json')
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump({
                'pdf_path': self.pdf_path,
                'total_pages': len(self.pdf.pages),
                'metadata': self.metadata,
                'extraction_date': '2024-01-01',
                'extractor_version': '1.0'
            }, f, indent=2, ensure_ascii=False)
        
        # Save table of contents
        toc_file = os.path.join(output_dir, 'table_of_contents.json')
        with open(toc_file, 'w', encoding='utf-8') as f:
            json.dump(self.table_of_contents, f, indent=2, ensure_ascii=False)
        
        # Save chapter structure
        chapters_file = os.path.join(output_dir, 'chapters_structure.json')
        with open(chapters_file, 'w', encoding='utf-8') as f:
            json.dump(self.chapters, f, indent=2, ensure_ascii=False)
        
        # Save musical concepts
        concepts_file = os.path.join(output_dir, 'musical_concepts.json')
        concepts_data = [
            {
                'concept': concept.concept,
                'category': concept.category,
                'cultural_origin': concept.cultural_origin,
                'description': concept.description,
                'page_reference': concept.page_reference
            }
            for concept in self.extracted_concepts
        ]
        with open(concepts_file, 'w', encoding='utf-8') as f:
            json.dump(concepts_data, f, indent=2, ensure_ascii=False)
        
        # Save Q&A pairs
        qa_file = os.path.join(output_dir, 'qa_pairs.json')
        qa_data = [
            {
                'question': qa.question,
                'answer': qa.answer,
                'question_type': qa.question_type,
                'topic': qa.topic,
                'difficulty': qa.difficulty,
                'page_reference': qa.page_reference
            }
            for qa in self.qa_pairs
        ]
        with open(qa_file, 'w', encoding='utf-8') as f:
            json.dump(qa_data, f, indent=2, ensure_ascii=False)
        
        print(f"✓ All data saved to {output_dir}")
    
    def extract_sample_data(self, max_pages: int = 10) -> Dict:
        """Extract sample data for initial analysis"""
        sample_data = {
            'document_info': {
                'title': 'Jazz Orchestra Portraits of Thailand',
                'author': 'Tanarat Chaichana',
                'total_pages': len(self.pdf.pages),
                'processed_pages': max_pages
            },
            'extracted_content': [],
            'musical_concepts': [],
            'qa_pairs': [],
            'statistics': {}
        }
        
        # Process sample pages
        for page_num in range(min(max_pages, len(self.pdf.pages))):
            page = self.pdf.pages[page_num]
            text = page.extract_text()
            
            if text:
                # Extract content
                sample_data['extracted_content'].append({
                    'page_number': page_num + 1,
                    'text_sample': text[:500]  # First 500 characters
                })
                
                # Extract concepts
                concepts = self.extract_musical_concepts(text, page_num + 1)
                sample_data['musical_concepts'].extend(concepts)
                self.extracted_concepts.extend(concepts)
                
                # Generate Q&A
                qa_pairs = self.generate_qa_pairs(text, page_num + 1)
                sample_data['qa_pairs'].extend(qa_pairs)
                self.qa_pairs.extend(qa_pairs)
        
        # Add statistics
        sample_data['statistics'] = {
            'total_concepts': len(self.extracted_concepts),
            'total_qa_pairs': len(self.qa_pairs),
            'concepts_by_category': self._categorize_concepts(),
            'qa_by_type': self._categorize_qa()
        }
        
        return sample_data
    
    def _categorize_concepts(self) -> Dict:
        """Categorize concepts by type and origin"""
        categories = {}
        for concept in self.extracted_concepts:
            key = f"{concept.category}_{concept.cultural_origin}"
            categories[key] = categories.get(key, 0) + 1
        return categories
    
    def _categorize_qa(self) -> Dict:
        """Categorize Q&A by type"""
        types = {}
        for qa in self.qa_pairs:
            types[qa.question_type] = types.get(qa.question_type, 0) + 1
        return types
    
    def close(self):
        """Close the PDF file"""
        if self.pdf:
            self.pdf.close()

# Main execution
def main():
    """Main function to run the extraction"""
    
    # File path - update this to your PDF location
    pdf_path = '/home/user/uploaded_files/Tanarat Chaichana - PhD Dissertation [complete] 14_04_2022.pdf'
    output_dir = '/home/user/webapp/extracted_data'
    
    # Create extractor
    extractor = DissertationDataExtractor(pdf_path)
    
    # Open PDF
    if not extractor.open_pdf():
        return
    
    print("Starting dissertation data extraction...")
    
    # Extract basic structure
    extractor.extract_table_of_contents()
    extractor.extract_chapter_structure()
    
    # Extract sample data
    sample_data = extractor.extract_sample_data(max_pages=15)
    
    # Save sample data
    sample_file = os.path.join(output_dir, 'sample_extraction.json')
    os.makedirs(output_dir, exist_ok=True)
    
    with open(sample_file, 'w', encoding='utf-8') as f:
        json.dump(sample_data, f, indent=2, ensure_ascii=False, default=str)
    
    print(f"✓ Sample extraction completed and saved to {sample_file}")
    
    # Extract detailed content from Chapter 1
    if 1 in extractor.chapters:
        chapter_1_content = extractor.extract_chapter_content(1, max_pages=10)
        chapter_file = os.path.join(output_dir, 'chapter_1_content.json')
        
        with open(chapter_file, 'w', encoding='utf-8') as f:
            json.dump(chapter_1_content, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"✓ Chapter 1 content extracted and saved")
    
    # Save all extracted data
    extractor.save_extracted_data(output_dir)
    
    # Print summary
    print("\n=== Extraction Summary ===")
    print(f"Pages processed: {sample_data['document_info']['processed_pages']}")
    print(f"Musical concepts found: {sample_data['statistics']['total_concepts']}")
    print(f"Q&A pairs generated: {sample_data['statistics']['total_qa_pairs']}")
    print(f"Concepts by category: {sample_data['statistics']['concepts_by_category']}")
    print(f"Q&A by type: {sample_data['statistics']['qa_by_type']}")
    
    # Close PDF
    extractor.close()
    
    print("\n✓ Extraction completed successfully!")

if __name__ == "__main__":
    main()