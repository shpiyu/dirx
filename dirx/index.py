import os
import sys
from typing import List
from dirx.models import Paper
from dirx.generator import generate_html_index
from dirx.config import setup_logging
from tqdm import tqdm
from dirx.summarize import summarize_pdf

logger = setup_logging()

def index(directory: str, output_dir: str, include_summaries: bool = True):
    """
    Index all PDFs in the directory and generate an HTML index.
    
    Args:
        directory: Directory to search for PDF files
        output_dir: Directory to save the generated HTML index
        include_summaries: Whether to include PDF summaries (may be slow for many files)
    """
    # Find all PDFs
    papers = find_pdfs(directory)
    if not papers:
        logger.error("No PDF files found in the specified directory.")
        sys.exit(0)
    
    # Generate summaries if requested
    if include_summaries:
        logger.info("Generating summaries (this may take a while)...")
        from tqdm import tqdm
        from dirx.summarize import summarize_pdf
        
        for paper in tqdm(papers, desc="Processing PDFs"):
            try:
                paper.summary = summarize_pdf(paper.location)
            except Exception as e:
                logger.warning(f"Could not generate summary for {paper.name}: {str(e)}")
                paper.summary = "Summary not available"
    
    # Generate HTML index
    try:
        html_path = generate_html_index(papers, output_dir)
        print(f"\n✅ Generated index of {len(papers)} PDF files at: {html_path}")
        if include_summaries:
            print("Note: PDF summaries were included in the index.")
    except Exception as e:
        logger.error(f"Failed to generate HTML index: {e}")
        sys.exit(1)

def find_pdfs(directory: str) -> List[Paper]:
    """Find all PDF files in the given directory and its subdirectories."""
    papers = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.lower().endswith('.pdf'):
                file_path = os.path.join(root, file)
                papers.append(Paper(name=file, location=file_path))
    return papers