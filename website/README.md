# Java Interview Guide - Website Documentation

This is the static website for the Java Interview Guide documentation, built for GitHub Pages.

## Structure

```
website/
├── index.html          # Main entry point
├── toc.json            # Table of contents (all sections and chapters)
├── .nojekyll          # Disables Jekyll processing on GitHub Pages
└── content/           # Chapter content as JSON files
    ├── 01-java-fundamentals/
    ├── 02-oop-concepts/
    ├── ... (16 sections total)
```

## Features

- **Responsive Design**: Works on desktop and mobile
- **Collapsible Sidebar**: Organized by 16 sections with expandable chapters
- **Search/Filter**: Real-time filtering of TOC
- **Syntax Highlighting**: Code blocks highlighted with highlight.js (GitHub Dark theme)
- **Copy Code**: One-click copy for code blocks
- **Breadcrumb Navigation**: Easy navigation between sections
- **Keyboard Support**: ESC to close sidebar on mobile

## Local Development

```bash
# Serve locally
cd website
python3 -m http.server 8000
# Open http://localhost:8000
```

## Deploying to GitHub Pages

1. Push the `website/` folder to a `gh-pages` branch, or
2. Use GitHub Actions to deploy from `main` branch `website/` folder

### GitHub Actions Workflow Example

```yaml
name: Deploy to GitHub Pages
on:
  push:
    branches: [main]
    paths:
      - 'website/**'
      - 'sections/**'
      - 'generate_website.py'

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.x'
      - name: Install dependencies
        run: pip install markdown
      - name: Generate website
        run: python generate_website.py
      - name: Deploy to GitHub Pages
        uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./website
```

## Regenerating Content

After updating markdown files in `sections/`, run:

```bash
python3 generate_website.py
```

This will:
1. Scan all sections and chapters
2. Convert markdown to HTML
3. Save as JSON files in `website/content/`
4. Update `toc.json`