import os
import datetime
from typing import List
from dirx.models import Paper

def generate_html_index(papers: List[Paper], output_dir: str) -> str:
    """Generate an HTML file with a table of papers and return the file path."""
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, 'index.html')
    
    # Generate HTML content
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Dirx</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1 {{ color: #333; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
        th {{ background-color: #f4f4f4; position: sticky; top: 0; }}
        tr:hover {{ background-color: #f5f5f5; }}
        a {{ color: #0066cc; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        .summary {{ max-width: 500px; white-space: normal; word-wrap: break-word; }}
    </style>
</head>
<body>
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <h1>Dirx: {os.path.basename(output_dir.rstrip('/'))}</h1>
        <div>Total PDFs: {len(papers)}</div>
    </div>
    <p>Generated on {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    <table>
        <thead>
            <tr>
                <th>#</th>
                <th>Paper Title</th>
                <th>Summary</th>
                <th>Location</th>
            </tr>
        </thead>
        <tbody>
"""
    # Add table rows
    for i, paper in enumerate(papers, 1):
        html_content += f"""            <tr>
                <td>{i}</td>
                <td><a href="{paper.location}" target="_blank">{paper.name}</a></td>
                <td class="summary">{paper.summary if hasattr(paper, 'summary') and paper.summary else 'No summary available'}</td>
                <td>{paper.location}</td>
            </tr>
"""
    
    html_content += """        </tbody>
    </table>
</body>
</html>"""
    
    # Write to file
    with open(output_file, 'w') as f:
        f.write(html_content)
    
    return output_file