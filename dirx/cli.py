import argparse
import sys
from pathlib import Path
from dirx.config import setup_logging
from dirx.index import index
from dirx.summarize import summarize_pdf

logger = setup_logging()

def main():
    parser = argparse.ArgumentParser(description="PDF tools: summarize and index PDF files")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Summarize command
    summarize_parser = subparsers.add_parser("summarize", help="Summarize a PDF")
    summarize_parser.add_argument("--file", "-f", required=True, help="Path to the PDF file")
    
    # Index command
    index_parser = subparsers.add_parser("index", help="List all PDFs in a directory")
    index_parser.add_argument("--directory", "-d", required=True, help="Directory to search for PDF files")
    index_parser.add_argument("--out", "-o", help="Output directory for index.html")
    index_parser.add_argument("--no-summaries", action="store_false", dest="include_summaries", 
                           help="Skip generating PDF summaries")

    args = parser.parse_args()
    
    if args.command == "summarize":
        try:
            summary = summarize_pdf(args.file)
            print("\n✨ One-Line Summary:\n")
            print(summary)
        except Exception as e:
            logger.error(f"Error summarizing PDF: {e}")
            sys.exit(1)

    elif args.command == "index":
        if not Path(args.directory).is_dir():
            logger.error(f"Directory not found: {args.directory}")
            sys.exit(1)
                
        # Default output directory is the same as input directory if not specified
        output_dir = args.out if args.out else args.directory
        index(args.directory, output_dir, include_summaries=args.include_summaries) 
        
    
    sys.exit(0)

if __name__ == "__main__":
    main()