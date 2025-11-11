#!/usr/bin/env python3
"""
Web Scraper - Extract content from websites in AI-friendly formats
"""

import requests
from bs4 import BeautifulSoup
import json
from typing import Dict, List, Optional
from urllib.parse import urljoin, urlparse


class WebScraper:
    """A simple web scraper that extracts content in AI-friendly formats."""

    def __init__(self, user_agent: Optional[str] = None):
        """
        Initialize the web scraper.

        Args:
            user_agent: Custom user agent string (optional)
        """
        self.user_agent = user_agent or "Mozilla/5.0 (compatible; WebScraper/1.0)"
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": self.user_agent})

    def fetch_page(self, url: str, timeout: int = 10) -> requests.Response:
        """
        Fetch a web page.

        Args:
            url: The URL to fetch
            timeout: Request timeout in seconds

        Returns:
            Response object
        """
        try:
            response = self.session.get(url, timeout=timeout)
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            raise Exception(f"Failed to fetch {url}: {str(e)}")

    def extract_text(self, url: str) -> Dict:
        """
        Extract clean text content from a webpage.

        Args:
            url: The URL to scrape

        Returns:
            Dictionary with extracted content
        """
        response = self.fetch_page(url)
        soup = BeautifulSoup(response.content, 'lxml')

        # Remove script and style elements
        for element in soup(['script', 'style', 'nav', 'footer', 'aside']):
            element.decompose()

        # Extract title
        title = soup.title.string if soup.title else "No title"

        # Extract main content
        main_content = soup.find('main') or soup.find('article') or soup.body

        # Get text
        text = main_content.get_text(separator='\n', strip=True) if main_content else ""

        # Clean up whitespace
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        clean_text = '\n'.join(lines)

        return {
            "url": url,
            "title": title.strip() if title else "",
            "content": clean_text,
            "content_length": len(clean_text)
        }

    def extract_links(self, url: str) -> List[Dict]:
        """
        Extract all links from a webpage.

        Args:
            url: The URL to scrape

        Returns:
            List of dictionaries containing link information
        """
        response = self.fetch_page(url)
        soup = BeautifulSoup(response.content, 'lxml')

        links = []
        for link in soup.find_all('a', href=True):
            absolute_url = urljoin(url, link['href'])
            links.append({
                "text": link.get_text(strip=True),
                "url": absolute_url
            })

        return links

    def extract_structured_data(self, url: str) -> Dict:
        """
        Extract structured data including headings, paragraphs, and lists.

        Args:
            url: The URL to scrape

        Returns:
            Dictionary with structured content
        """
        response = self.fetch_page(url)
        soup = BeautifulSoup(response.content, 'lxml')

        # Extract title
        title = soup.title.string if soup.title else "No title"

        # Extract headings
        headings = []
        for i in range(1, 7):
            for heading in soup.find_all(f'h{i}'):
                headings.append({
                    "level": i,
                    "text": heading.get_text(strip=True)
                })

        # Extract paragraphs
        paragraphs = [p.get_text(strip=True) for p in soup.find_all('p') if p.get_text(strip=True)]

        # Extract lists
        lists = []
        for ul in soup.find_all(['ul', 'ol']):
            items = [li.get_text(strip=True) for li in ul.find_all('li', recursive=False)]
            lists.append({
                "type": ul.name,
                "items": items
            })

        return {
            "url": url,
            "title": title.strip() if title else "",
            "headings": headings,
            "paragraphs": paragraphs,
            "lists": lists
        }

    def to_markdown(self, structured_data: Dict) -> str:
        """
        Convert structured data to Markdown format.

        Args:
            structured_data: The structured data dictionary

        Returns:
            Markdown formatted string
        """
        md_parts = [f"# {structured_data['title']}\n"]
        md_parts.append(f"Source: {structured_data['url']}\n")

        if structured_data.get('headings'):
            md_parts.append("## Content Structure\n")
            for heading in structured_data['headings']:
                prefix = '#' * heading['level']
                md_parts.append(f"{prefix} {heading['text']}\n")

        if structured_data.get('paragraphs'):
            md_parts.append("\n## Main Content\n")
            for para in structured_data['paragraphs']:
                md_parts.append(f"{para}\n")

        if structured_data.get('lists'):
            md_parts.append("\n## Lists\n")
            for lst in structured_data['lists']:
                for item in lst['items']:
                    prefix = "-" if lst['type'] == 'ul' else "1."
                    md_parts.append(f"{prefix} {item}\n")

        return '\n'.join(md_parts)

    def scrape(self, url: str, output_format: str = "json") -> str:
        """
        Scrape a URL and return content in the specified format.

        Args:
            url: The URL to scrape
            output_format: Output format - 'json', 'text', or 'markdown'

        Returns:
            Scraped content in the requested format
        """
        if output_format == "text":
            data = self.extract_text(url)
            return f"Title: {data['title']}\nURL: {data['url']}\n\n{data['content']}"

        elif output_format == "markdown":
            data = self.extract_structured_data(url)
            return self.to_markdown(data)

        else:  # json
            data = self.extract_structured_data(url)
            return json.dumps(data, indent=2, ensure_ascii=False)


def main():
    """Example usage of the web scraper."""
    import sys

    if len(sys.argv) < 2:
        print("Usage: python scraper.py <url> [format]")
        print("Formats: json (default), text, markdown")
        sys.exit(1)

    url = sys.argv[1]
    output_format = sys.argv[2] if len(sys.argv) > 2 else "json"

    scraper = WebScraper()
    try:
        result = scraper.scrape(url, output_format)
        print(result)
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
