import os
import json
import re
import markdown
from pathlib import Path

SECTIONS_DIR = Path("sections")
TARGET_DIR = Path("docs")
TARGET_DIR.mkdir(parents=True, exist_ok=True)
(TARGET_DIR / ".nojekyll").touch()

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
        for l in content.splitlines():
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
        
        chapters.append({
            "num": c_num,
            "title": c_title,
            "filename": c_name,
            "path": f"{s_name}/{c_name}.html",
            "raw_html": html_content
        })
        
    toc.append({
        "section_num": s_num,
        "section_id": s_name,
        "title": s_title,
        "chapters": chapters
    })

# Now generate standalone HTML pages for every chapter inside docs/<section>/<chapter>.html
for section in toc:
    s_id = section["section_id"]
    sec_dir = TARGET_DIR / s_id
    sec_dir.mkdir(parents=True, exist_ok=True)
    
    for ch in section["chapters"]:
        ch_filename = f"{ch['filename']}.html"
        ch_path = sec_dir / ch_filename
        
        # Build standalone page HTML with full sidebar navigation and embedded content
        # We compute relative depth for assets if needed, or use absolute paths / relative links
        
        standalone_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{ch['title']} — {section['title']} | Java Interview Guide</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.2.0/github-markdown-light.min.css">
    <style>
        * {{ box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            margin: 0;
            display: flex;
            min-height: 100vh;
            background-color: #f8fafc;
            color: #0f172a;
        }}
        /* Sidebar */
        .sidebar {{
            width: 320px;
            background-color: #0f172a;
            color: #f8fafc;
            position: fixed;
            height: 100vh;
            left: 0;
            top: 0;
            overflow-y: auto;
            border-right: 1px solid #1e293b;
            display: flex;
            flex-direction: column;
            z-index: 100;
        }}
        .sidebar-header {{
            padding: 20px;
            background-color: #020617;
            border-bottom: 1px solid #1e293b;
        }}
        .sidebar-header h2 {{
            margin: 0 0 8px 0;
            font-size: 1.15rem;
            font-weight: 700;
            color: #38bdf8;
        }}
        .search-box {{
            width: 100%;
            padding: 8px 12px;
            border-radius: 6px;
            border: 1px solid #334155;
            background-color: #1e293b;
            color: #f8fafc;
            font-size: 0.9rem;
            outline: none;
        }}
        .search-box:focus {{
            border-color: #38bdf8;
        }}
        .nav-sections {{
            padding: 10px 0;
            flex: 1;
        }}
        .section-group {{
            margin-bottom: 4px;
        }}
        .section-title {{
            padding: 10px 20px;
            font-size: 0.85rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #94a3b8;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: rgba(255,255,255,0.02);
        }}
        .section-title:hover {{
            background-color: rgba(255,255,255,0.05);
            color: #f8fafc;
        }}
        .chapter-list {{
            list-style: none;
            padding: 0;
            margin: 0;
            display: none;
            background-color: rgba(0,0,0,0.15);
        }}
        .section-group.active .chapter-list {{
            display: block;
        }}
        .chapter-list li a {{
            display: block;
            padding: 8px 20px 8px 32px;
            color: #cbd5e1;
            text-decoration: none;
            font-size: 0.88rem;
            border-left: 3px solid transparent;
            transition: all 0.15s ease;
        }}
        .chapter-list li a:hover {{
            color: #38bdf8;
            background-color: rgba(56, 189, 248, 0.05);
        }}
        .chapter-list li.active a {{
            color: #38bdf8;
            background-color: rgba(56, 189, 248, 0.1);
            border-left-color: #38bdf8;
            font-weight: 600;
        }}

        /* Main Content */
        .main-container {{
            margin-left: 320px;
            flex: 1;
            display: flex;
            flex-direction: column;
            min-width: 0;
        }}
        .topbar {{
            background: #ffffff;
            border-bottom: 1px solid #e2e8f0;
            padding: 16px 32px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            position: sticky;
            top: 0;
            z-index: 99;
            box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        }}
        .breadcrumb {{
            font-size: 0.9rem;
            color: #64748b;
        }}
        .breadcrumb span {{
            color: #0f172a;
            font-weight: 600;
        }}
        .content-area {{
            padding: 40px;
            max-width: 960px;
            margin: 0 auto;
            width: 100%;
            background: #ffffff;
            border-radius: 8px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            margin-top: 32px;
            margin-bottom: 64px;
        }}
        .markdown-body {{
            box-sizing: border-box;
            min-width: 200px;
            max-width: 100%;
            margin: 0 auto;
            font-size: 16px;
        }}
        .markdown-body pre {{
            background-color: #f1f5f9 !important;
            border-radius: 8px !important;
            padding: 16px !important;
        }}
        .markdown-body code {{
            background-color: #f1f5f9;
            padding: 0.2em 0.4em;
            border-radius: 4px;
            font-size: 85%;
        }}
        .markdown-body pre code {{
            background-color: transparent;
            padding: 0;
        }}
        
        .pagination {{
            display: flex;
            justify-content: space-between;
            margin-top: 48px;
            padding-top: 24px;
            border-top: 1px solid #e2e8f0;
        }}
        .btn {{
            display: inline-flex;
            align-items: center;
            padding: 10px 18px;
            background-color: #2563eb;
            color: white;
            border-radius: 6px;
            text-decoration: none;
            font-weight: 500;
            font-size: 0.9rem;
            transition: background-color 0.15s;
        }}
        .btn:hover {{
            background-color: #1d4ed8;
        }}
        .btn.secondary {{
            background-color: #f1f5f9;
            color: #334155;
            border: 1px solid #cbd5e1;
        }}
        .btn.secondary:hover {{
            background-color: #e2e8f0;
        }}
        .home-link {{
            font-size: 0.85rem;
            color: #38bdf8;
            text-decoration: none;
            display: inline-block;
            margin-bottom: 12px;
        }}
        .home-link:hover {{
            text-decoration: underline;
        }}

        @media(max-width: 768px) {{
            .sidebar {{ width: 100%; position: relative; height: auto; }}
            .main-container {{ margin-left: 0; }}
        }}
    </style>
</head>
<body>

    <nav class="sidebar">
        <div class="sidebar-header">
            <a href="../index.html" class="home-link">← Back to Overview</a>
            <h2>Java Interview Guide</h2>
            <input type="text" class="search-box" id="searchBox" placeholder="Filter topics...">
        </div>
        <div class="nav-sections" id="navSections">
            <!-- Populated via JS -->
        </div>
    </nav>

    <main class="main-container">
        <header class="topbar">
            <div class="breadcrumb">
                {section['title']} / <span>{ch['title']}</span>
            </div>
            <div>
                <a href="../index.html" class="btn secondary" style="padding: 6px 12px; font-size: 0.8rem;">Home</a>
            </div>
        </header>

        <div class="content-area">
            <article class="markdown-body">
                {ch['raw_html']}
            </article>

            <div class="pagination" id="pagination">
                <!-- Populated via JS -->
            </div>
        </div>
    </main>

    <script>
        const toc = {json.dumps(toc)};
        const currentPath = "{s_id}/{ch['filename']}";

        function renderSidebar() {{
            const container = document.getElementById('navSections');
            container.innerHTML = '';
            
            toc.forEach(sec => {{
                const group = document.createElement('div');
                group.className = 'section-group';
                if (sec.section_id === "{s_id}") {{
                    group.classList.add('active');
                }}

                const titleDiv = document.createElement('div');
                titleDiv.className = 'section-title';
                titleDiv.innerHTML = `<span>${{sec.section_num}}. ${{sec.title}}</span> <span>▾</span>`;
                titleDiv.onclick = () => group.classList.toggle('active');
                group.appendChild(titleDiv);

                const ul = document.createElement('ul');
                ul.className = 'chapter-list';

                sec.chapters.forEach(chap => {{
                    const li = document.createElement('li');
                    if (chap.path === currentPath + ".html") {{
                        li.className = 'active';
                    }}
                    const a = document.createElement('a');
                    a.href = "../" + chap.path;
                    a.textContent = chap.title;
                    li.appendChild(a);
                    ul.appendChild(li);
                }});

                group.appendChild(ul);
                container.appendChild(group);
            }});
        }}

        function setupPagination() {{
            let flatChapters = [];
            toc.forEach(sec => {{
                sec.chapters.forEach(chap => {{
                    flatChapters.push(chap);
                }});
            }});

            const currentIndex = flatChapters.findIndex(c => c.path === currentPath + ".html");
            const pag = document.getElementById('pagination');
            
            let prevBtn = currentIndex > 0 ? `<a href="../${{flatChapters[currentIndex - 1].path}}" class="btn secondary">← ${{flatChapters[currentIndex - 1].title}}</a>` : '<div></div>';
            let nextBtn = currentIndex < flatChapters.length - 1 ? `<a href="../${{flatChapters[currentIndex + 1].path}}" class="btn"> ${{flatChapters[currentIndex + 1].title}} →</a>` : '<div></div>';

            pag.innerHTML = prevBtn + nextBtn;
        }}

        function setupSearch() {{
            const searchBox = document.getElementById('searchBox');
            searchBox.oninput = (e) => {{
                const term = e.target.value.toLowerCase();
                const groups = document.querySelectorAll('.section-group');
                groups.forEach(group => {{
                    const items = group.querySelectorAll('.chapter-list li');
                    let matchGroup = false;
                    items.forEach(li => {{
                        const text = li.textContent.toLowerCase();
                        if (text.includes(term)) {{
                            li.style.display = '';
                            matchGroup = true;
                        }} else {{
                            li.style.display = 'none';
                        }}
                    }});
                    if (matchGroup || term === '') {{
                        group.style.display = '';
                        if (term !== '') group.classList.add('active');
                    }} else {{
                        group.style.display = 'none';
                    }}
                }});
            }};
        }}

        renderSidebar();
        setupPagination();
        setupSearch();
    </script>
</body>
</html>
        """
        ch_path.write_text(standalone_html, encoding='utf-8')

# Also generate index.html in docs/ for the landing page
landing_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Java Interview Guide - Documentation</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.2.0/github-markdown-light.min.css">
    <style>
        * {{ box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            margin: 0;
            display: flex;
            min-height: 100vh;
            background-color: #f8fafc;
            color: #0f172a;
        }}
        .sidebar {{
            width: 320px;
            background-color: #0f172a;
            color: #f8fafc;
            position: fixed;
            height: 100vh;
            left: 0;
            top: 0;
            overflow-y: auto;
            border-right: 1px solid #1e293b;
            display: flex;
            flex-direction: column;
            z-index: 100;
        }}
        .sidebar-header {{
            padding: 20px;
            background-color: #020617;
            border-bottom: 1px solid #1e293b;
        }}
        .sidebar-header h2 {{
            margin: 0 0 8px 0;
            font-size: 1.15rem;
            font-weight: 700;
            color: #38bdf8;
        }}
        .search-box {{
            width: 100%;
            padding: 8px 12px;
            border-radius: 6px;
            border: 1px solid #334155;
            background-color: #1e293b;
            color: #f8fafc;
            font-size: 0.9rem;
            outline: none;
        }}
        .search-box:focus {{
            border-color: #38bdf8;
        }}
        .nav-sections {{
            padding: 10px 0;
            flex: 1;
        }}
        .section-group {{
            margin-bottom: 4px;
        }}
        .section-title {{
            padding: 10px 20px;
            font-size: 0.85rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #94a3b8;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
            background-color: rgba(255,255,255,0.02);
        }}
        .section-title:hover {{
            background-color: rgba(255,255,255,0.05);
            color: #f8fafc;
        }}
        .chapter-list {{
            list-style: none;
            padding: 0;
            margin: 0;
            display: none;
            background-color: rgba(0,0,0,0.15);
        }}
        .section-group.active .chapter-list {{
            display: block;
        }}
        .chapter-list li a {{
            display: block;
            padding: 8px 20px 8px 32px;
            color: #cbd5e1;
            text-decoration: none;
            font-size: 0.88rem;
            border-left: 3px solid transparent;
            transition: all 0.15s ease;
        }}
        .chapter-list li a:hover {{
            color: #38bdf8;
            background-color: rgba(56, 189, 248, 0.05);
        }}

        .main-container {{
            margin-left: 320px;
            flex: 1;
            display: flex;
            flex-direction: column;
            min-width: 0;
        }}
        .topbar {{
            background: #ffffff;
            border-bottom: 1px solid #e2e8f0;
            padding: 16px 32px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            position: sticky;
            top: 0;
            z-index: 99;
            box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
        }}
        .breadcrumb {{
            font-size: 0.9rem;
            color: #64748b;
            font-weight: 600;
        }}
        .content-area {{
            padding: 40px;
            max-width: 960px;
            margin: 0 auto;
            width: 100%;
            background: #ffffff;
            border-radius: 8px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            margin-top: 32px;
            margin-bottom: 64px;
        }}
        .hero {{
            text-align: center;
            padding: 40px 20px;
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: white;
            border-radius: 12px;
            margin-bottom: 40px;
        }}
        .hero h1 {{
            margin: 0 0 12px 0;
            font-size: 2.2rem;
            color: #38bdf8;
        }}
        .hero p {{
            margin: 0;
            color: #94a3b8;
            font-size: 1.1rem;
        }}
        .section-card {{
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 20px 24px;
            margin-bottom: 20px;
            transition: transform 0.15s, box-shadow 0.15s;
        }}
        .section-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
        }}
        .section-card h3 {{
            margin-top: 0;
            color: #0f172a;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        .section-card ul {{
            margin: 12px 0 0 0;
            padding-left: 20px;
        }}
        .section-card li {{
            margin-bottom: 6px;
        }}
        .section-card a {{
            color: #2563eb;
            text-decoration: none;
        }}
        .section-card a:hover {{
            text-decoration: underline;
        }}

        @media(max-width: 768px) {{
            .sidebar {{ width: 100%; position: relative; height: auto; }}
            .main-container {{ margin-left: 0; }}
        }}
    </style>
</head>
<body>

    <nav class="sidebar">
        <div class="sidebar-header">
            <h2>Java Interview Guide</h2>
            <input type="text" class="search-box" id="searchBox" placeholder="Filter topics...">
        </div>
        <div class="nav-sections" id="navSections"></div>
    </nav>

    <main class="main-container">
        <header class="topbar">
            <div class="breadcrumb">Overview & Documentation Index</div>
            <div>
                <a href="https://github.com" target="_blank" class="btn secondary" style="padding: 6px 12px; font-size: 0.8rem;">GitHub Repository</a>
            </div>
        </header>

        <div class="content-area">
            <div class="hero">
                <h1>Java Interview & Architecture Guide</h1>
                <p>Comprehensive technical guides, deep-dives, system design patterns, and algorithmic preparation.</p>
            </div>

            <div id="sectionsOverview">
                <!-- Populated via JS -->
            </div>
        </div>
    </main>

    <script>
        const toc = {json.dumps(toc)};

        function renderSidebar() {{
            const container = document.getElementById('navSections');
            container.innerHTML = '';
            
            toc.forEach(sec => {{
                const group = document.createElement('div');
                group.className = 'section-group';

                const titleDiv = document.createElement('div');
                titleDiv.className = 'section-title';
                titleDiv.innerHTML = `<span>${{sec.section_num}}. ${{sec.title}}</span> <span>▾</span>`;
                titleDiv.onclick = () => group.classList.toggle('active');
                group.appendChild(titleDiv);

                const ul = document.createElement('ul');
                ul.className = 'chapter-list';

                sec.chapters.forEach(chap => {{
                    const li = document.createElement('li');
                    const a = document.createElement('a');
                    a.href = chap.path;
                    a.textContent = chap.title;
                    li.appendChild(a);
                    ul.appendChild(li);
                }});

                group.appendChild(ul);
                container.appendChild(group);
            }});
        }}

        function renderOverview() {{
            const container = document.getElementById('sectionsOverview');
            container.innerHTML = '';

            toc.forEach(sec => {{
                const card = document.createElement('div');
                card.className = 'section-card';
                
                let html = `<h3><span>${{sec.section_num}}. ${{sec.title}}</span> <span style="font-size: 0.8rem; color: #64748b;">${{sec.chapters.length}} chapters</span></h3><ul>`;
                sec.chapters.forEach(chap => {{
                    html += `<li><a href="${{chap.path}}">${{chap.title}}</a></li>`;
                }});
                html += `</ul>`;
                card.innerHTML = html;
                container.appendChild(card);
            }});
        }}

        function setupSearch() {{
            const searchBox = document.getElementById('searchBox');
            searchBox.oninput = (e) => {{
                const term = e.target.value.toLowerCase();
                const groups = document.querySelectorAll('.section-group');
                groups.forEach(group => {{
                    const items = group.querySelectorAll('.chapter-list li');
                    let matchGroup = false;
                    items.forEach(li => {{
                        const text = li.textContent.toLowerCase();
                        if (text.includes(term)) {{
                            li.style.display = '';
                            matchGroup = true;
                        }} else {{
                            li.style.display = 'none';
                        }}
                    }});
                    if (matchGroup || term === '') {{
                        group.style.display = '';
                        if (term !== '') group.classList.add('active');
                    }} else {{
                        group.style.display = 'none';
                    }}
                }});
            }};
        }}

        renderSidebar();
        renderOverview();
        setupSearch();
    </script>
</body>
</html>
"""

(TARGET_DIR / "index.html").write_text(landing_html, encoding='utf-8')
print("Successfully generated standalone HTML pages for all chapters and sections in docs/")
