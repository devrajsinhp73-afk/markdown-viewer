"""
Usage: python mdviewer.py your_file.md
Or just: python mdviewer.py (will look for .md files in current directory)
"""

from flask import Flask, render_template_string, jsonify
import markdown
import sys
import os
import webbrowser
import threading
import time
from datetime import datetime

app = Flask(__name__)

# Store markdown content globally
md_content = ""
md_filename = ""
md_filepath = ""
last_modified = 0

HTML_TEMPLATE = r"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{{ filename }}</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f5f5;
            padding: 20px;
            transition: background 0.3s, color 0.3s;
        }
        
        body.dark-mode {
            background: #1e293b;
            color: #e2e8f0;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 40px 60px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            border-radius: 8px;
            transition: background 0.3s, color 0.3s;
        }
        
        body.dark-mode .container {
            background: #334155;
            color: #e2e8f0;
        }
        
        /* Headers */
        h1, h2, h3, h4, h5, h6 {
            margin-top: 24px;
            margin-bottom: 16px;
            font-weight: 600;
            line-height: 1.25;
            color: #1a1a1a;
        }
        
        body.dark-mode h1, 
        body.dark-mode h2, 
        body.dark-mode h3, 
        body.dark-mode h4, 
        body.dark-mode h5, 
        body.dark-mode h6 {
            color: #f1f5f9;
        }
        
        h1 {
            font-size: 2.5em;
            border-bottom: 3px solid #6366f1;
            padding-bottom: 10px;
            margin-top: 0;
        }
        
        h2 {
            font-size: 2em;
            border-bottom: 2px solid #e5e7eb;
            padding-bottom: 8px;
            margin-top: 40px;
        }
        
        body.dark-mode h2 {
            border-bottom-color: #475569;
        }
        
        h3 {
            font-size: 1.5em;
            color: #4b5563;
        }
        
        body.dark-mode h3 {
            color: #cbd5e1;
        }
        
        h4 {
            font-size: 1.25em;
            color: #6b7280;
        }
        
        body.dark-mode h4 {
            color: #94a3b8;
        }
        
        /* Paragraphs */
        p {
            margin-bottom: 16px;
            line-height: 1.7;
        }
        
        /* Lists */
        ul, ol {
            margin-bottom: 16px;
            padding-left: 2em;
        }
        
        li {
            margin-bottom: 8px;
        }
        
        /* Code blocks */
        pre {
            background: #1e293b;
            color: #e2e8f0;
            padding: 16px;
            border-radius: 6px;
            overflow-x: auto;
            margin-bottom: 16px;
            border-left: 4px solid #6366f1;
        }
        
        code {
            background: #f1f5f9;
            color: #e11d48;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
        }
        
        body.dark-mode code {
            background: #475569;
            color: #fca5a5;
        }
        
        pre code {
            background: transparent;
            color: #e2e8f0;
            padding: 0;
        }
        
        /* Syntax highlighting support */
        .highlight {
            background: #1e293b;
            color: #e2e8f0;
            padding: 16px;
            border-radius: 6px;
            overflow-x: auto;
            margin-bottom: 16px;
            border-left: 4px solid #6366f1;
        }
        
        /* Definition lists */
        dl {
            margin-bottom: 16px;
        }
        
        dt {
            font-weight: 600;
            margin-top: 16px;
            color: #1a1a1a;
        }
        
        body.dark-mode dt {
            color: #f1f5f9;
        }
        
        dd {
            margin-left: 2em;
            margin-bottom: 8px;
        }
        
        /* Abbreviations */
        abbr[title] {
            border-bottom: 1px dotted #6366f1;
            cursor: help;
        }
        
        /* Footnotes */
        .footnote {
            font-size: 0.9em;
            color: #6b7280;
        }
        
        body.dark-mode .footnote {
            color: #94a3b8;
        }
        
        /* Strikethrough */
        del {
            text-decoration: line-through;
            color: #6b7280;
        }
        
        body.dark-mode del {
            color: #94a3b8;
        }
        
        /* Inline emphasis */
        em {
            font-style: italic;
        }
        
        strong {
            font-weight: 600;
            color: #1a1a1a;
        }
        
        body.dark-mode strong {
            color: #f1f5f9;
        }
        
        /* Tables */
        table {
            border-collapse: collapse;
            width: 100%;
            margin-bottom: 16px;
            overflow: hidden;
            border-radius: 6px;
        }
        
        th, td {
            border: 1px solid #e5e7eb;
            padding: 12px;
            text-align: left;
        }
        
        body.dark-mode th,
        body.dark-mode td {
            border-color: #475569;
        }
        
        th {
            background: #6366f1;
            color: white;
            font-weight: 600;
        }
        
        tr:nth-child(even) {
            background: #f9fafb;
        }
        
        body.dark-mode tr:nth-child(even) {
            background: #475569;
        }
        
        tr:hover {
            background: #f3f4f6;
        }
        
        body.dark-mode tr:hover {
            background: #64748b;
        }
        
        /* Blockquotes */
        blockquote {
            border-left: 4px solid #6366f1;
            padding-left: 16px;
            margin: 16px 0;
            color: #6b7280;
            font-style: italic;
        }
        
        body.dark-mode blockquote {
            color: #94a3b8;
        }
        
        /* Links */
        a {
            color: #6366f1;
            text-decoration: none;
            border-bottom: 1px solid transparent;
            transition: border-bottom 0.2s;
        }
        
        a:hover {
            border-bottom: 1px solid #6366f1;
        }
        
        /* Horizontal rule */
        hr {
            border: none;
            border-top: 2px solid #e5e7eb;
            margin: 32px 0;
        }
        
        body.dark-mode hr {
            border-top-color: #475569;
        }
        
        /* Table of contents styling */
        .toc {
            background: #f9fafb;
            border: 2px solid #e5e7eb;
            border-radius: 6px;
            padding: 20px;
            margin-bottom: 30px;
        }
        
        body.dark-mode .toc {
            background: #475569;
            border-color: #64748b;
        }
        
        .toc h2 {
            margin-top: 0;
            font-size: 1.3em;
            border-bottom: none;
        }
        
        .toc ul {
            list-style-type: none;
            padding-left: 0;
        }
        
        .toc li {
            margin-bottom: 8px;
            padding-left: 20px;
        }
        
        .toc li.level-2 {
            padding-left: 0;
            font-weight: 600;
        }
        
        .toc li.level-3 {
            padding-left: 20px;
        }
        
        /* Top bar */
        .topbar {
            background: #1e293b;
            color: white;
            padding: 15px 30px;
            border-radius: 8px 8px 0 0;
            margin: -40px -60px 30px -60px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .topbar h3 {
            margin: 0;
            color: white;
            font-size: 1.2em;
        }
        
        .topbar .controls {
            display: flex;
            gap: 15px;
            align-items: center;
        }
        
        .topbar .meta {
            font-size: 0.9em;
            color: #94a3b8;
        }
        
        .topbar button {
            background: #6366f1;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 0.9em;
            transition: background 0.3s;
        }
        
        .topbar button:hover {
            background: #4f46e5;
        }
        
        /* Scroll to top button */
        #scrollTop {
            position: fixed;
            bottom: 30px;
            right: 30px;
            background: #6366f1;
            color: white;
            border: none;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            font-size: 20px;
            cursor: pointer;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
            display: none;
            transition: all 0.3s;
        }
        
        #scrollTop:hover {
            background: #4f46e5;
            transform: translateY(-3px);
        }
        
        /* Search modal */
        #searchModal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.7);
            z-index: 1000;
            justify-content: center;
            align-items: flex-start;
            padding-top: 100px;
        }
        
        #searchModal.active {
            display: flex;
        }
        
        .search-box {
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
            width: 90%;
            max-width: 600px;
        }
        
        body.dark-mode .search-box {
            background: #334155;
        }
        
        .search-box input {
            width: 100%;
            padding: 15px;
            font-size: 1.1em;
            border: 2px solid #e5e7eb;
            border-radius: 8px;
            outline: none;
        }
        
        body.dark-mode .search-box input {
            background: #475569;
            border-color: #64748b;
            color: #e2e8f0;
        }
        
        .search-box input:focus {
            border-color: #6366f1;
        }
        
        .search-results {
            margin-top: 20px;
            max-height: 400px;
            overflow-y: auto;
        }
        
        .search-result-item {
            padding: 10px;
            border-bottom: 1px solid #e5e7eb;
            cursor: pointer;
            transition: background 0.2s;
        }
        
        body.dark-mode .search-result-item {
            border-bottom-color: #475569;
        }
        
        .search-result-item:hover {
            background: #f9fafb;
        }
        
        body.dark-mode .search-result-item:hover {
            background: #475569;
        }
        
        .search-result-item mark {
            background: #fef08a;
            padding: 2px 4px;
            border-radius: 3px;
        }
        
        body.dark-mode .search-result-item mark {
            background: #854d0e;
            color: #fef08a;
        }
        
        /* Live reload indicator */
        #reloadIndicator {
            position: fixed;
            bottom: 30px;
            left: 30px;
            background: #10b981;
            color: white;
            padding: 10px 20px;
            border-radius: 6px;
            font-size: 0.9em;
            display: none;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.2);
        }
        
        #reloadIndicator.show {
            display: block;
            animation: slideIn 0.3s;
        }
        
        @keyframes slideIn {
            from {
                transform: translateX(-100px);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .container {
                padding: 20px;
            }
            
            h1 {
                font-size: 2em;
            }
            
            h2 {
                font-size: 1.5em;
            }
            
            .topbar {
                flex-direction: column;
                gap: 10px;
            }
            
            .topbar .controls {
                width: 100%;
                justify-content: space-between;
            }
        }
        
        /* Print styles */
        @media print {
            body {
                background: white;
            }
            
            .container {
                box-shadow: none;
                padding: 0;
            }
            
            .topbar, #scrollTop, #searchModal, #reloadIndicator {
                display: none;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="topbar">
            <h3>📖 {{ filename }}</h3>
            <div class="controls">
                <button id="searchBtn">🔍 Search (Ctrl+K)</button>
                <button id="darkModeBtn">🌙 Dark Mode</button>
                <div class="meta">
                    Live Reload: <span id="liveReloadStatus">ON</span>
                </div>
            </div>
        </div>
        
        <div class="content">
            {{ content | safe }}
        </div>
    </div>
    
    <button id="scrollTop" onclick="scrollToTop()">↑</button>
    
    <div id="searchModal">
        <div class="search-box">
            <input type="text" id="searchInput" placeholder="Search in document... (ESC to close)" onkeyup="performSearch(this.value)">
            <div class="search-results" id="searchResults"></div>
        </div>
    </div>
    
    <div id="reloadIndicator">📝 Content updated!</div>
    
    <script>
        // Dark mode toggle
        let darkMode = localStorage.getItem('darkMode') === 'true';
        
        if (darkMode) {
            document.body.classList.add('dark-mode');
        }

        // Initialize dark mode button label
        const __dmBtn = document.getElementById('darkModeBtn');
        if (__dmBtn) {
            __dmBtn.textContent = darkMode ? '☀️ Light Mode' : '🌙 Dark Mode';
        }

        // Expose toggle to window and update button label when toggled
        window.toggleDarkMode = function() {
            darkMode = !darkMode;
            document.body.classList.toggle('dark-mode');
            localStorage.setItem('darkMode', darkMode);
            const btn = document.getElementById('darkModeBtn');
            if (btn) btn.textContent = darkMode ? '☀️ Light Mode' : '🌙 Dark Mode';
        }
        
        // Scroll to top button
        window.onscroll = function() {
            const btn = document.getElementById('scrollTop');
            if (document.body.scrollTop > 300 || document.documentElement.scrollTop > 300) {
                btn.style.display = 'block';
            } else {
                btn.style.display = 'none';
            }
        };
        
        function scrollToTop() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        }
        
        // Add anchor links to headers
        document.querySelectorAll('h1, h2, h3, h4, h5, h6').forEach(header => {
            const id = header.textContent.toLowerCase()
                .replace(/[^a-z0-9]+/g, '-')
                .replace(/(^-|-$)/g, '');
            header.id = id;
        });
        
        // Generate Table of Contents
        function generateTOC() {
            const headers = document.querySelectorAll('h2, h3');
            if (headers.length < 3) return; // Don't show TOC for short documents
            
            const toc = document.createElement('div');
            toc.className = 'toc';
            toc.innerHTML = '<h2>📋 Table of Contents</h2><ul>';
            
            const ul = toc.querySelector('ul');
            
            headers.forEach(h => {
                const level = h.tagName.toLowerCase();
                const li = document.createElement('li');
                li.className = `level-${level.charAt(1)}`;
                li.innerHTML = `<a href="#${h.id}">${h.textContent}</a>`;
                ul.appendChild(li);
            });
            
            const content = document.querySelector('.content');
            const firstElement = content.firstElementChild;
            if (firstElement) {
                content.insertBefore(toc, firstElement.nextSibling);
            }
        }
        
        generateTOC();
        
        // Syntax highlighting for code blocks
        document.querySelectorAll('pre code').forEach(block => {
            let text = block.textContent;
            
            // Python keywords
            text = text.replace(/\b(def|class|import|from|return|if|else|elif|for|while|try|except|with|as|in|is|not|and|or|True|False|None|async|await|lambda|yield|break|continue|pass|raise|finally|assert|global|nonlocal)\b/g, 
                '<span style="color: #c678dd">$1</span>');
            
                // Strings
                // Highlight string literals (keep the original text via $&)
                text = text.replace(/(["'`])(?:(?=(\\?))\\2.)*?\1/g, '<span style="color: #98c379">$&</span>');
            
            // Comments
            text = text.replace(/(#.*$|\/\/.*$|\/\*[\s\S]*?\*\/)/gm, 
                '<span style="color: #5c6370">$1</span>');
            
            // Numbers
            text = text.replace(/\b(\d+\.?\d*)\b/g, 
                '<span style="color: #d19a66">$1</span>');
            
            // Functions
            text = text.replace(/\b([a-zA-Z_]\w*)\s*(?=\()/g,
                '<span style="color: #61afef">$1</span>');
            
            block.innerHTML = text;
        });
        
        // Search functionality
        let searchModal = document.getElementById('searchModal');
        let searchInput = document.getElementById('searchInput');
        let searchResults = document.getElementById('searchResults');
        let allTextNodes = [];
        
        // Collect all text nodes for searching
        function collectTextNodes() {
            allTextNodes = [];
            const walker = document.createTreeWalker(
                document.querySelector('.content'),
                NodeFilter.SHOW_TEXT,
                null,
                false
            );
            
            let node;
            while (node = walker.nextNode()) {
                if (node.textContent.trim()) {
                    allTextNodes.push(node);
                }
            }
        }
        
        collectTextNodes();
        
        window.toggleSearch = function() {
            searchModal.classList.toggle('active');
            if (searchModal.classList.contains('active')) {
                searchInput.focus();
                searchInput.value = '';
                searchResults.innerHTML = '';
            }
        }

        document.getElementById('searchBtn').addEventListener('click', toggleSearch);
        document.getElementById('darkModeBtn').addEventListener('click', toggleDarkMode);
        
        window.performSearch = function(query) {
            searchResults.innerHTML = '';
            // Re-collect text nodes in case DOM has changed (TOC, highlights, etc.)
            collectTextNodes();
            
            if (query.length < 2) {
                return;
            }
            
            const regex = new RegExp(query, 'gi');
            const results = [];
            
            allTextNodes.forEach(node => {
                if (regex.test(node.textContent)) {
                    const parent = node.parentElement;
                    let context = node.textContent;
                    
                    // Highlight matches
                    const highlighted = context.replace(regex, match => `<mark>${match}</mark>`);
                    
                    // Truncate long contexts
                    if (highlighted.length > 150) {
                        const matchIndex = context.toLowerCase().indexOf(query.toLowerCase());
                        const start = Math.max(0, matchIndex - 50);
                        const end = Math.min(highlighted.length, matchIndex + 100);
                        const truncated = (start > 0 ? '...' : '') + 
                                        highlighted.substring(start, end) + 
                                        (end < highlighted.length ? '...' : '');
                        results.push({ parent, text: truncated });
                    } else {
                        results.push({ parent, text: highlighted });
                    }
                }
            });
            
            if (results.length === 0) {
                searchResults.innerHTML = '<div style="padding: 20px; text-align: center; color: #6b7280;">No results found</div>';
                return;
            }
            
            results.forEach(result => {
                const div = document.createElement('div');
                div.className = 'search-result-item';
                div.innerHTML = result.text;
                div.onclick = () => {
                    result.parent.scrollIntoView({ behavior: 'smooth', block: 'center' });
                    toggleSearch();
                };
                searchResults.appendChild(div);
            });
            
            const countDiv = document.createElement('div');
            countDiv.style.padding = '10px';
            countDiv.style.fontSize = '0.9em';
            countDiv.style.color = '#6b7280';
            countDiv.textContent = `Found ${results.length} result(s)`;
            searchResults.insertBefore(countDiv, searchResults.firstChild);
        }
        
        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            // Ctrl+K or Cmd+K for search
            if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
                e.preventDefault();
                toggleSearch();
            }
            
            // ESC to close search
            if (e.key === 'Escape' && searchModal.classList.contains('active')) {
                toggleSearch();
            }
        });
        
        // Close search when clicking outside
        searchModal.addEventListener('click', (e) => {
            if (e.target === searchModal) {
                toggleSearch();
            }
        });
        
        // Live reload functionality
        let lastModified = {{ last_modified }};
        
        function checkForUpdates() {
            fetch('/check_update')
                .then(response => response.json())
                .then(data => {
                    if (data.modified > lastModified) {
                        lastModified = data.modified;
                        
                        // Show indicator
                        const indicator = document.getElementById('reloadIndicator');
                        indicator.classList.add('show');
                        
                        // Reload page after short delay
                        setTimeout(() => {
                            location.reload();
                        }, 1000);
                    }
                })
                .catch(err => {
                    console.log('Live reload check failed:', err);
                    document.getElementById('liveReloadStatus').textContent = 'OFF';
                });
        }
        
        // Check for updates every 5 seconds (reduced CPU/network overhead)
        setInterval(checkForUpdates, 5000);
        
        // Smooth scrolling for anchor links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    # Remove escape backslashes that prevent markdown rendering
    cleaned_content = md_content.replace('\\#', '#').replace('\\*', '*').replace('\\-', '-')
    
    html_content = markdown.markdown(
        cleaned_content, 
        extensions=[
            'tables',           # Table support
            'fenced_code',      # Code blocks with ```
            'toc',              # Table of contents
            'nl2br',            # Newline to <br>
            'sane_lists',       # Better list handling
            'extra',            # Includes: abbr, attr_list, def_list, fenced_code, footnotes, tables, and more
            'codehilite',       # Syntax highlighting for code blocks
            'smarty'            # Smart quotes, dashes, ellipses
        ],
        extension_configs={
            'codehilite': {
                'css_class': 'highlight',
                'linenums': False
            }
        }
    )
    return render_template_string(
        HTML_TEMPLATE, 
        content=html_content, 
        filename=md_filename,
        last_modified=last_modified
    )

@app.route('/check_update')
def check_update():
    """Check if markdown file has been modified"""
    try:
        current_mtime = os.path.getmtime(md_filepath)
        return jsonify({'modified': current_mtime})
    except:
        return jsonify({'modified': last_modified})

@app.route('/<path:filename>')
def serve_file(filename):
    """Serve additional files like LICENSE, other .md files, etc."""
    try:
        # Get the directory where the markdown file is located
        file_dir = os.path.dirname(md_filepath)
        file_path = os.path.join(file_dir, filename)
        
        # Security check - prevent directory traversal
        if not os.path.abspath(file_path).startswith(os.path.abspath(file_dir)):
            return "Access denied", 403
        
        # Check if file exists
        if not os.path.exists(file_path):
            return f"File not found: {filename}", 404
        
        # Read and serve the file
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # If it's a markdown file, render it
        if filename.endswith('.md'):
            cleaned_content = content.replace('\\#', '#').replace('\\*', '*').replace('\\-', '-')
            html_content = markdown.markdown(
                cleaned_content, 
                extensions=[
                    'tables', 'fenced_code', 'toc', 'nl2br', 'sane_lists',
                    'extra', 'codehilite', 'smarty'
                ],
                extension_configs={'codehilite': {'css_class': 'highlight', 'linenums': False}}
            )
            return render_template_string(
                HTML_TEMPLATE, 
                content=html_content, 
                filename=filename,
                last_modified=os.path.getmtime(file_path)
            )
        
        # For plain text files (LICENSE, etc.), wrap in simple HTML
        return f'<html><head><meta charset="UTF-8"><title>{filename}</title><style>body{{font-family:monospace;padding:20px;white-space:pre-wrap;}}</style></head><body>{content}</body></html>'
    
    except Exception as e:
        return f"Error loading file: {str(e)}", 500

def open_browser():
    """Open browser after short delay"""
    time.sleep(1.5)
    webbrowser.open('http://localhost:5555')

def find_markdown_files():
    """Find all .md files in current directory"""
    md_files = [f for f in os.listdir('.') if f.endswith('.md')]
    return md_files

def reload_content():
    """Reload markdown content from file"""
    global md_content, last_modified
    try:
        with open(md_filepath, 'r', encoding='utf-8') as f:
            md_content = f.read()
        last_modified = os.path.getmtime(md_filepath)
    except Exception as e:
        print(f"Error reloading content: {e}")

def main():
    global md_content, md_filename, md_filepath, last_modified
    
    print("=" * 60)
    print("📖 Enhanced Markdown Viewer")
    print("=" * 60)
    
    # Get markdown file
    if len(sys.argv) > 1:
        md_file = sys.argv[1]
    else:
        # Look for markdown files
        md_files = find_markdown_files()
        
        if not md_files:
            print("\n❌ No markdown files found in current directory!")
            print("Usage: python mdviewer.py your_file.md")
            sys.exit(1)
        
        if len(md_files) == 1:
            md_file = md_files[0]
            print(f"\n✓ Found: {md_file}")
        else:
            print("\n🔍 Found multiple markdown files:")
            for i, f in enumerate(md_files, 1):
                print(f"   {i}. {f}")
            
            choice = input(f"\nSelect file (1-{len(md_files)}): ").strip()
            try:
                idx = int(choice) - 1
                md_file = md_files[idx]
            except (ValueError, IndexError):
                print("❌ Invalid choice!")
                sys.exit(1)
    
    # Check if file exists
    if not os.path.exists(md_file):
        print(f"\n❌ File not found: {md_file}")
        sys.exit(1)
    
    # Read markdown file
    try:
        md_filepath = os.path.abspath(md_file)
        with open(md_filepath, 'r', encoding='utf-8') as f:
            md_content = f.read()
        md_filename = os.path.basename(md_file)
        last_modified = os.path.getmtime(md_filepath)
        
        print(f"\n✓ Loaded: {md_file}")
        print(f"✓ Size: {len(md_content)} characters")
        print(f"\n🌐 Starting viewer at: http://localhost:5555")
        print("   Opening browser in 1.5 seconds...")
        print("\n💡 New Features:")
        print("   • Press Ctrl+K to search")
        print("   • Click 'Dark Mode' button to toggle theme")
        print("   • Auto-generated Table of Contents")
        print("   • Live reload (auto-refresh on file changes)")
        print("\n💡 Press Ctrl+C to stop the viewer\n")
        
        # Open browser in background thread
        threading.Thread(target=open_browser, daemon=True).start()
        
        # Start Flask server
        app.run(debug=False, port=5555, host='127.0.0.1')
        
    except Exception as e:
        print(f"\n❌ Error reading file: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()