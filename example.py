#!/usr/bin/env python3
"""
Example usage of the Web Scraper
"""

from scraper import WebScraper
import json


def example_basic_scraping():
    """Basic scraping example."""
    print("=" * 60)
    print("Example 1: Basic Text Extraction")
    print("=" * 60)

    scraper = WebScraper()

    # Example URL (using a reliable test site)
    url = "https://example.com"

    # Extract text
    text_data = scraper.extract_text(url)
    print(f"\nTitle: {text_data['title']}")
    print(f"Content length: {text_data['content_length']} characters")
    print(f"\nFirst 200 characters:")
    print(text_data['content'][:200] + "...")


def example_json_output():
    """Example of JSON output."""
    print("\n" + "=" * 60)
    print("Example 2: JSON Output (Structured Data)")
    print("=" * 60)

    scraper = WebScraper()
    url = "https://example.com"

    # Get JSON output
    json_output = scraper.scrape(url, "json")
    data = json.loads(json_output)

    print(f"\nTitle: {data['title']}")
    print(f"Number of headings: {len(data['headings'])}")
    print(f"Number of paragraphs: {len(data['paragraphs'])}")

    print("\nFirst paragraph:")
    if data['paragraphs']:
        print(data['paragraphs'][0])


def example_markdown_output():
    """Example of Markdown output."""
    print("\n" + "=" * 60)
    print("Example 3: Markdown Output")
    print("=" * 60)

    scraper = WebScraper()
    url = "https://example.com"

    # Get Markdown output
    markdown = scraper.scrape(url, "markdown")

    print("\nMarkdown output:")
    print(markdown[:400] + "...")


def example_link_extraction():
    """Example of extracting links."""
    print("\n" + "=" * 60)
    print("Example 4: Link Extraction")
    print("=" * 60)

    scraper = WebScraper()
    url = "https://example.com"

    # Extract links
    links = scraper.extract_links(url)

    print(f"\nFound {len(links)} links")
    print("\nFirst 5 links:")
    for i, link in enumerate(links[:5]):
        print(f"{i+1}. {link['text'][:50]}: {link['url']}")


def example_structured_data():
    """Example of getting structured data."""
    print("\n" + "=" * 60)
    print("Example 5: Structured Data Extraction")
    print("=" * 60)

    scraper = WebScraper()
    url = "https://example.com"

    # Get structured data
    data = scraper.extract_structured_data(url)

    print(f"\nPage: {data['title']}")

    if data['headings']:
        print("\nHeadings found:")
        for heading in data['headings'][:5]:
            indent = "  " * (heading['level'] - 1)
            print(f"{indent}H{heading['level']}: {heading['text']}")

    if data['lists']:
        print(f"\nNumber of lists: {len(data['lists'])}")
        print(f"First list type: {data['lists'][0]['type']}")
        print(f"Items in first list: {len(data['lists'][0]['items'])}")


def example_ai_ready_output():
    """Example showing AI-ready output."""
    print("\n" + "=" * 60)
    print("Example 6: AI-Ready Output")
    print("=" * 60)

    scraper = WebScraper()
    url = "https://example.com"

    # Get content in different formats suitable for AI

    # 1. For feeding to ChatGPT/Claude
    print("\n[1] Markdown format for conversational AI:")
    markdown = scraper.scrape(url, "markdown")
    ai_prompt = f"""Please summarize the following webpage content:

{markdown}
"""
    print(ai_prompt[:300] + "...")

    # 2. For structured processing
    print("\n[2] JSON format for structured AI processing:")
    json_data = scraper.scrape(url, "json")
    data = json.loads(json_data)
    print(f"Ready to process {len(data['paragraphs'])} paragraphs")
    print(f"Structure: {list(data.keys())}")

    # 3. For embeddings/RAG systems
    print("\n[3] Plain text for embeddings/RAG:")
    text = scraper.scrape(url, "text")
    print(f"Text length: {len(text)} characters")
    print(f"First 150 chars: {text[:150]}...")


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("WEB SCRAPER - USAGE EXAMPLES")
    print("=" * 60)

    try:
        example_basic_scraping()
        example_json_output()
        example_markdown_output()
        example_link_extraction()
        example_structured_data()
        example_ai_ready_output()

        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60)

    except Exception as e:
        print(f"\nError running examples: {str(e)}")
        print("\nNote: These examples require internet connectivity.")
        print("Make sure you have installed dependencies with: uv pip install -e .")


if __name__ == "__main__":
    main()
