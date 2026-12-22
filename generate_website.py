import os
import json
import re
import markdown
import shutil
from pathlib import Path

SECTIONS_DIR = Path("sections")
TARGET_DIRS = [Path("website"), Path("docs")]

for tdir in TARGET_DIRS:
    content_dir = tdir / "content"
    content_dir.mkdir(parents=True, exist_ok=True)
    # create .nojekyll
    (tdir / ".nojekyll").touch()

# Discover sections and files
section_folders = sorted([f for f in SECTIONS_DIR.iterdir() if f.is_dir() and not f.name.startswith('.')])
toc = []

for s_dir in section_folders:
    s_name = s_dir.name
    parts = s_name.split('-', 1)
    s_num = parts[0]
    s_title = parts[1].replace('-', ' ').title() if len(parts) > 1 else s_name
    
    readme_path = s_dir / "README.md"
    if readme_path.exists():
        content = readme_path.read_text(encoding='utf-8', errors='ignore')
        lines = content.splitlines()
        for l in lines:
            if l.startswith('# '):
                s_title = l[2:].strip()
                break

    chapter_files = sorted([f for f in s_dir.glob("*.md") if f.name != "README.md"])
    chapters = []
    
    for cf in chapter_files:
        c_name = cf.stem
        c_parts = c_name.split('-', 1)
        c_num = c_parts[0] if c_parts[0].isdigit() else "00"
        c_title = c_parts[1].replace('-', ' ').title() if len(c_parts) > 1 else c_name
        
        md_text = cf.read_text(encoding='utf-8', errors='ignore')
        h1_match = re.search(r'^#\s+(.+)$', md_text, re.MULTILINE)
        if h1_match:
            c_title = h1_match.group(1).strip()
            
        html_content = markdown.markdown(md_text, extensions=['fenced_code', 'codehilite', 'tables', 'toc'])
        
        page_data = {
            "section": s_title,
            "section_num": s_num,
            "section_id": s_name,
            "title": c_title,
            "filename": c_name,
            "content": html_content
        }
        
        for tdir in TARGET_DIRS:
            out_file = tdir / "content" / s_name / f"{c_name}.json"
            out_file.parent.mkdir(parents=True, exist_ok=True)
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

# Write TOC json and copy index.html if needed
for tdir in TARGET_DIRS:
    (tdir / "toc.json").write_text(json.dumps(toc, indent=2), encoding='utf-8')

print(f"Generated TOC and content for {len(toc)} sections across {[str(d) for d in TARGET_DIRS]}.")
