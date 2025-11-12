#!/usr/bin/env python3
"""Extract text from PDF resume"""

import PyPDF2
import sys

def extract_pdf_text(pdf_path):
    """Extract text from PDF file"""
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            
            for page_num, page in enumerate(pdf_reader.pages, 1):
                page_text = page.extract_text()
                text += f"\n--- Page {page_num} ---\n"
                text += page_text
            
            return text
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"

if __name__ == "__main__":
    pdf_path = "knowledge_base/Resume_Anurag_Gumidelli_Sep14.pdf"
    text = extract_pdf_text(pdf_path)
    print(text)
