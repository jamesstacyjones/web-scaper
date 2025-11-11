# Web Scraper - AI-Friendly Format

A simple, powerful web scraper built with Python and managed with `uv`. Extracts web content and outputs it in formats optimized for AI consumption (JSON, Markdown, or plain text).

## Features

- Extract clean text content from any webpage
- Output in multiple AI-friendly formats:
  - **JSON**: Structured data with headings, paragraphs, and lists
  - **Markdown**: Clean, formatted text ideal for AI processing
  - **Plain Text**: Simple text extraction
- Built-in link extraction
- Automatic cleanup of scripts, styles, and navigation elements

## Prerequisites

- Python 3.8 or higher
- `uv` package manager

### Install uv

If you don't have `uv` installed:

```bash
# On macOS and Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Setup

1. Clone or download this repository

2. Install dependencies using `uv`:

```bash
uv pip install -e .
```

Or create a virtual environment and install:

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -e .
```

## Usage

### Command Line

Basic usage:

```bash
# JSON format (default)
python scraper.py https://example.com

# Markdown format
python scraper.py https://example.com markdown

# Plain text format
python scraper.py https://example.com text
```

### Python Script

```python
from scraper import WebScraper

# Create scraper instance
scraper = WebScraper()

# Get content as JSON
json_data = scraper.scrape("https://example.com", "json")
print(json_data)

# Get content as Markdown
markdown = scraper.scrape("https://example.com", "markdown")
print(markdown)

# Get plain text
text = scraper.scrape("https://example.com", "text")
print(text)

# Extract just text content
text_data = scraper.extract_text("https://example.com")
print(text_data['content'])

# Extract all links
links = scraper.extract_links("https://example.com")
for link in links:
    print(f"{link['text']}: {link['url']}")

# Get structured data
structured = scraper.extract_structured_data("https://example.com")
print(structured)
```

## Output Formats

### JSON Format
Includes structured data with:
- Page title
- Headings (with hierarchy levels)
- Paragraphs
- Lists
- Source URL

Perfect for feeding into AI models that expect structured data.

### Markdown Format
Clean, readable format with:
- Headers and subheaders
- Content organized hierarchically
- Lists and paragraphs
- Source attribution

Ideal for AI models trained on markdown or for further processing.

### Plain Text Format
Simple text extraction with:
- Page title
- Clean content
- Minimal formatting

Best for quick extraction and basic text analysis.

## Examples

See `example.py` for detailed usage examples.

```bash
python example.py
```

## Using with AI Models

The output formats are designed to be directly usable with AI models:

1. **For ChatGPT/Claude**: Use markdown or text format
2. **For API-based models**: Use JSON format
3. **For embeddings/RAG**: Use text or markdown format

Example with AI:
```python
from scraper import WebScraper

scraper = WebScraper()
content = scraper.scrape("https://example.com", "markdown")

# Now feed 'content' to your AI model
# prompt = f"Summarize this content:\n\n{content}"
```

## Project Structure

```
.
├── pyproject.toml    # uv project configuration
├── scraper.py        # Main scraper module
├── example.py        # Usage examples
└── README.md         # This file
```

## Dependencies

- `beautifulsoup4`: HTML parsing
- `requests`: HTTP requests
- `lxml`: Fast HTML/XML parsing
- `markdown`: Markdown support

All managed automatically by `uv`.

## Tips

1. **Respect robots.txt**: Always check if scraping is allowed
2. **Rate limiting**: Add delays between requests for large-scale scraping
3. **Error handling**: The scraper includes basic error handling
4. **Custom headers**: Initialize with custom user agent if needed

```python
scraper = WebScraper(user_agent="MyBot/1.0")
```

## Troubleshooting

**Issue**: Dependencies not installing
```bash
# Try syncing with uv
uv pip sync pyproject.toml
```

**Issue**: SSL certificate errors
```bash
# Update certificates on your system or use requests with verify=False (not recommended for production)
```

**Issue**: Unable to extract content
- Some websites require JavaScript rendering (this scraper doesn't handle JS)
- For JS-heavy sites, consider using Playwright or Selenium

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions welcome! Feel free to submit issues or pull requests.
