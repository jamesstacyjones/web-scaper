# Quick Start Guide

Get up and running with the web scraper in 3 steps!

## Step 1: Install uv

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Step 2: Install Dependencies

```bash
# Create virtual environment
uv venv

# Activate it
source .venv/bin/activate  # Linux/Mac
# OR
.venv\Scripts\activate     # Windows

# Install packages
uv pip install beautifulsoup4 requests lxml markdown
```

## Step 3: Use the Scraper

### Option A: Command Line

```bash
# Get JSON output (default)
python scraper.py https://your-url-here.com

# Get Markdown output (best for AI)
python scraper.py https://your-url-here.com markdown

# Get plain text
python scraper.py https://your-url-here.com text
```

### Option B: Python Script

```python
from scraper import WebScraper

scraper = WebScraper()

# Get content as markdown (AI-friendly)
content = scraper.scrape("https://your-url-here.com", "markdown")
print(content)

# Now feed this to ChatGPT, Claude, or any AI!
```

## What You Get

The scraper outputs in 3 AI-friendly formats:

1. **JSON** - Structured data with headings, paragraphs, lists
2. **Markdown** - Clean formatted text perfect for AI prompts
3. **Text** - Simple plain text extraction

## Example: Using with AI

```python
from scraper import WebScraper

scraper = WebScraper()
content = scraper.scrape("https://example.com", "markdown")

# Copy and paste 'content' into ChatGPT/Claude with a prompt like:
# "Summarize this article: [paste content here]"
```

## Troubleshooting

**"403 Forbidden" errors?**
- Some sites block scrapers - try a different URL
- Or add delays: `time.sleep(2)` between requests

**No internet connection?**
- Check your network
- Try: `python test_scraper.py` to verify setup

**Import errors?**
- Make sure you activated the virtual environment
- Run: `uv pip install beautifulsoup4 requests lxml markdown`

## More Examples

See `example.py` for detailed examples:
```bash
python example.py
```

See `README.md` for complete documentation.

## That's It!

You're ready to scrape web content for AI processing!
