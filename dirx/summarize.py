import os
import re
import fitz  # PyMuPDF
from typing import List
from transformers import pipeline
from dirx.models import Paper

def summarize_pdf(pdf_path: str) -> str:
    """Summarize the content of a PDF file."""
    
    # Extract text
    text = extract_abstract_or_firstpage(pdf_path)
    if not text:
        raise ValueError("Could not extract any text from the PDF.")

    # Load Pegasus summarizer
    summarizer = pipeline("summarization", model="google/pegasus-xsum")

    # Summarize
    summary = summarizer(
        text,
        max_length=30,   # one- or two-liner
        min_length=10,
        do_sample=False
    )
    return summary[0]['summary_text']


def extract_abstract_or_firstpage(pdf_path: str) -> str:
    """Extract abstract section from a PDF, or fallback to first page."""
    doc = fitz.open(pdf_path)
    text = ""

    # Read first 3 pages (abstract almost always here)
    for page_num in range(min(3, len(doc))):
        text += doc[page_num].get_text("text")

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    # Try to find "Abstract" section between Abstract and Introduction/Keywords
    match = re.search(r"(?:Abstract|ABSTRACT)(.*?)(?:Introduction|INTRODUCTION|Keywords|KEYWORDS)", text)
    if match:
        return match.group(1).strip()

    # Fallback: use just the first page if abstract not found
    first_page_text = doc[0].get_text("text")
    return re.sub(r"\s+", " ", first_page_text).strip()