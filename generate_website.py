import os
import json
import re
import markdown
from pathlib import Path

SECTIONS_DIR = Path("sections")
WEBSITE_DIR = Path("website")
CONTENT_DIR = WEBSITE_DIR / "content"
CONTENT_DIR.mkdir(parents=True, exist_ok=True)

# Discover sections and files
structure = {}

# We want custom titles for sections based on folder names or README.md
section_folders = sorted([f for f in SECTIONS_DIR.iterdir() if f.is_dir() and not f.name.startswith('.')])

toc = []

for s_dir in section_folders:
    s_name = s_dir.name
    # parse title e.g. "01-java-fundamentals" -> "Java Fundamentals"
    parts = s_name.split('-', 1)
    s_num = parts[0]
    s_title = parts[1].replace('-', ' ').title() if len(parts) > 1 else s_name
    
    # check for README.md in section
    readme_path = s_dir / "README.md"
    section_desc = ""
    if readme_path.exists():
        content = readme_path.read_text(encoding='utf-8', errors='ignore')
        # extract first few lines or description
        lines = content.splitlines()
        for l in lines:
            if l.startswith('# '):
                s_title = l[2:].strip()
                break

    chapter_files = sorted([f for f in s_dir.glob("*.md") if f.name != "README.md"])
    
    chapters = []
    for cf in chapter_files:
        c_name = cf.stem
        # e.g. "01-java-vs-other-languages" -> "Java Vs Other Languages"
        c_parts = c_name.split('-', 1)
        c_num = c_parts[0] if c_parts[0].isdigit() else "00"
        c_title = c_parts[1].replace('-', ' ').title() if len(c_parts) > 1 else c_name
        
        # Read markdown content
        md_text = cf.read_text(encoding='utf-8', errors='ignore')
        
        # Extract title from first H1 if present
        h1_match = re.search(r'^#\s+(.+)$', md_text, re.MULTILINE)
        if h1_match:
            c_title = h1_match.group(1).strip()
            
        # Convert markdown to html with extensions
        html_content = markdown.markdown(md_text, extensions=['fenced_code', 'codehilite', 'tables', 'toc'])
        
        # Save compiled html or json
        rel_path = f"{s_name}/{c_name}.html"
        out_file = CONTENT_DIR / s_name / f"{c_name}.json"
        out_file.parent.mkdir(parents=True, exist_ok=True)
        
        page_data = {
            "section": s_title,
            "section_num": s_num,
            "section_id": s_name,
            "title": c_title,
            "filename": c_name,
            "content": html_content
        }
        out_file.write_text(json.dumps(page_data, indent=2), encoding='utf-8')
        
        chapters.append({
            "num": c_num,
            "title": c_title,
            "filename": c_name,
            "path": f"{s_name}/{c_name}"
        })
        
    toc.append({
        "section_num": s_num,
        "section_id": s_name,
        "title": s_title,
        "chapters": chapters
    })

# Write TOC json
(WEBSITE_DIR / "toc.json").write_text(json.dumps(toc, indent=2), encoding='utf-8')
print(f"Generated TOC with {len(toc)} sections.")
