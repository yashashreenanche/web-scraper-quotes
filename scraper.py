"""Web scraper for quotes.toscrape.com.

Fetches quotes, authors, and tags across all pages with polite delays,
saves them to quotes.json and quotes.txt, and prints a summary report.
"""

from collections import Counter
import json
import time
from typing import Optional
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"
HEADERS = {
    "User-Agent": "InternCircle-learning-project (student scraper; polite 1s delay)"
}
REQUEST_TIMEOUT = 10
POLITE_DELAY_SECONDS = 1

# Keep CSS selectors in one place so they are easy to update if the site changes.
SELECTORS = {
    "quote_card": "div.quote",
    "text": "span.text",
    "author": "small.author",
    "tag": "a.tag",
    "next_page": "li.next a",
}


def fetch_page(url: str) -> Optional[BeautifulSoup]:
    """Fetch a URL and return a BeautifulSoup object, or None on request failure."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return BeautifulSoup(response.text, "html.parser")
    except requests.RequestException as exc:
        print(f"Error fetching {url}: {exc}")
        return None


def parse_quotes(soup: BeautifulSoup) -> list[dict]:
    """Extract quote text, author, and tags from a parsed page."""
    quotes = []
    for card in soup.select(SELECTORS["quote_card"]):
        text_el = card.select_one(SELECTORS["text"])
        author_el = card.select_one(SELECTORS["author"])

        text = text_el.get_text(strip=True) if text_el else ""
        author = author_el.get_text(strip=True) if author_el else "Unknown"
        tags = [tag.get_text(strip=True) for tag in card.select(SELECTORS["tag"])]

        if text:
            quotes.append({
                "text": text,
                "author": author,
                "tags": tags,
            })
    return quotes


def scrape_all_quotes() -> list[dict]:
    """Scrape all pages starting from BASE_URL, following the Next link."""
    url: Optional[str] = BASE_URL + "/"
    all_quotes: list[dict] = []
    page_num = 1

    while url:
        print(f"Scraping page {page_num}: {url}")
        soup = fetch_page(url)
        if soup is None:
            break

        all_quotes.extend(parse_quotes(soup))

        next_link = soup.select_one(SELECTORS["next_page"])
        href = next_link.get("href") if next_link else None
        url = urljoin(BASE_URL, href) if href else None

        if url:
            page_num += 1
            time.sleep(POLITE_DELAY_SECONDS)

    return all_quotes


def save_json(quotes: list[dict], path: str = "quotes.json") -> None:
    """Save quotes to a UTF-8 JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(quotes, f, indent=2, ensure_ascii=False)


def save_text(quotes: list[dict], path: str = "quotes.txt") -> None:
    """Save quotes to a human-readable UTF-8 text file."""
    with open(path, "w", encoding="utf-8") as f:
        for idx, q in enumerate(quotes, start=1):
            tags_str = ", ".join(q["tags"]) if q["tags"] else "none"
            f.write(f"{idx}. {q['text']}\n")
            f.write(f"   — {q['author']} | Tags: {tags_str}\n\n")


def print_summary(quotes: list[dict]) -> None:
    """Print total quotes, most quoted author, and most common tag."""
    print("\n--- Scrape Summary ---")
    print(f"Total quotes scraped: {len(quotes)}")

    if not quotes:
        return

    author_counts = Counter(q["author"] for q in quotes)
    top_author, top_author_count = author_counts.most_common(1)[0]
    print(f"Most quoted author: {top_author} ({top_author_count} quotes)")

    tag_counts = Counter(tag for q in quotes for tag in q["tags"])
    if tag_counts:
        top_tag, top_tag_count = tag_counts.most_common(1)[0]
        print(f"Most common tag: {top_tag} ({top_tag_count} occurrences)")


if __name__ == "__main__":
    data = scrape_all_quotes()
    save_json(data, "quotes.json")
    save_text(data, "quotes.txt")
    print_summary(data)
