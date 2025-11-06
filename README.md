# Enhanced Markdown Viewer

A beautiful, feature-rich local markdown viewer with live reload, dark mode, and full-text search. Perfect for previewing README files, documentation, and any markdown content before pushing to GitHub.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Flask](https://img.shields.io/badge/flask-3.0+-lightgrey.svg)

## Features

- **Beautiful UI** - Clean, modern design with professional styling
- **Dark Mode** - Toggle between light and dark themes (persists across sessions)
- **Full-Text Search** - Press `Ctrl+K` to search through your document
- **Auto-Generated TOC** - Automatic table of contents for easy navigation
- **Live Reload** - Auto-refreshes when you save changes to your markdown file
- **Responsive Design** - Works great on all screen sizes
- **Smart Scrolling** - Smooth scroll-to-top button and anchor link navigation
- **Syntax Highlighting** - Color-coded code blocks for better readability
- **Tables, Lists, and More** - Full support for extended markdown syntax
- **Fast & Lightweight** - Loads instantly, minimal dependencies

## Quick Start

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/devrajsinhp73-afk/markdown-viewer.git
   cd markdown-viewer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Usage

**View a specific markdown file:**
```bash
python mdviewer.py your-file.md
```

**Auto-detect markdown files:**
```bash
python mdviewer.py
```
If multiple `.md` files exist in the current directory, you'll be prompted to choose one.

**Try the example:**
```bash
python mdviewer.py examples/demo.md
```

The viewer will automatically open in your default browser at `http://localhost:5555`

## Why Another Markdown Viewer?

There are many markdown viewers out there, but most have significant limitations:

- **Online viewers** - Require internet connection, privacy concerns with uploading your files
- **VSCode extensions** - Limited customization, heavy editor overhead just to preview a file
- **Standalone apps** - Bloated, slow to start, platform-specific installations
- **Static HTML generators** - No live reload, manual refresh needed for every change

This viewer was built to combine the best of all worlds:
- **Lightweight** - Single Python file, starts in under a second
- **Privacy-first** - Everything runs locally, no data leaves your machine
- **Developer-friendly** - Built by a developer, for developers who want quick, reliable previews
- **Fully customizable** - Easy to modify, extend, or integrate into your workflow
- **Just works** - No configuration needed, intelligent file detection, clean UI

## Why Flask Instead of Static HTML?

Here's why this project uses Flask rather than generating static HTML:

### Live Reload Magic
Flask enables **automatic file watching** - when you save changes to your markdown file, the viewer detects it and refreshes automatically. This is perfect for:
- Writing documentation and seeing changes instantly
- Iterating on README files before committing
- Live previewing while editing

### Dynamic Content Processing
- **On-the-fly markdown parsing** with multiple extensions (tables, code blocks, TOC, etc.)
- **Smart escaping** - automatically handles escaped markdown characters like `\#` and `\*`
- **Extension flexibility** - easy to add new markdown extensions or preprocessing steps

### Better Browser Integration
- Flask serves content with proper **MIME types and headers**
- **CORS-free** - no browser security restrictions like with `file://` URLs
- **Web APIs work correctly** - localStorage for dark mode, fetch for updates, etc.

### Development Convenience
- Single Python file - no need to manage separate HTML files
- Easy to extend with new features (export to PDF, markdown linting, etc.)
- Can be easily deployed as a web service if needed

### Minimal Overhead
- Flask is lightweight (~40KB)
- Development server is perfect for local use
- No complex setup - just `pip install` and run

> **Alternative**: If you want a static HTML generator, you can easily modify the code to save the rendered HTML to a file instead of serving it via Flask. But you'd lose live reload and dynamic features!

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+K` (or `Cmd+K`) | Open search |
| `ESC` | Close search |
| Click scroll-to-top button | Jump to top of page |

## Supported Markdown Features

- Headings (H1-H6)
- Bold, italic, strikethrough
- Lists (ordered, unordered, nested)
- Code blocks with syntax highlighting
- Inline code
- Tables
- Links and images
- Blockquotes
- Horizontal rules
- Task lists
- Definition lists
- Footnotes
- Abbreviations
- Smart quotes and typography

## Project Structure

```
markdown-viewer/
├── mdviewer.py          # Main application
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── LICENSE             # MIT License
├── .gitignore          # Git ignore rules
└── examples/           # Example markdown files
    └── demo.md         # Demo file showcasing features
```

## Requirements

- Python 3.8 or higher
- Flask 3.0+
- markdown 3.5+

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- Markdown parsing by [Python-Markdown](https://python-markdown.github.io/)
- Inspired by the need for a better local markdown preview tool

## Tips

- **Writing Documentation?** Use this to preview your README before committing
- **Taking Notes?** Great for viewing markdown notes with live updates
- **Learning Markdown?** See how different syntax renders in real-time
- **Presenting?** Use dark mode for easier viewing during presentations

---

Made by Devrajsinh for the markdown community.
