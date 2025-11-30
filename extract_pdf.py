#!/usr/bin/env python3
import PyPDF2
import sys

def extract_pdf_content(filename):
    try:
        with open(filename, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            total_pages = len(pdf_reader.pages)
            print(f"PDF has {total_pages} pages")
            
            # Extract text from first 50 pages to get an overview
            content = ""
            for i in range(min(50, total_pages)):
                page = pdf_reader.pages[i]
                text = page.extract_text()
                if text:
                    content += f"\n--- Page {i+1} ---\n"
                    content += text
            
            # Save to file
            with open('dissertation_extract.txt', 'w', encoding='utf-8') as out_file:
                out_file.write(content)
            
            print("Extracted content saved to dissertation_extract.txt")
            return content
            
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    extract_pdf_content("dissertation.pdf")