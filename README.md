# Web Scraper for Headlines & Quotes

A polite Python web scraper built with `requests` and `BeautifulSoup` that extracts quotes, authors, and tags from [quotes.toscrape.com](https://quotes.toscrape.com) and saves them to both `quotes.json` and `quotes.txt`.

## Source & Why It Is Allowed

- **Source:** `https://quotes.toscrape.com`
- **Why it is allowed:** `quotes.toscrape.com` is a public sandbox website created specifically for learning and practicing web scraping. It requires no login, contains no personal data, and explicitly permits automated scraping exercises.

## Politeness Rules

- **Descriptive User-Agent:** Sends a clear `User-Agent` header (`InternCircle-learning-project (student scraper; polite 1s delay)`).
- **Rate Limiting:** Waits `1` second (`time.sleep(1)`) between page requests so the server is never hammered.
- **Timeouts & Error Handling:** Uses `timeout=10` on all HTTP requests and handles `requests.RequestException` gracefully.
- **Centralized Selectors:** Keeps all CSS selectors in a single `SELECTORS` dictionary for easy maintenance.

## Setup & Usage

1. Create and activate a virtual environment (optional but recommended):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Run the scraper:
   ```powershell
   python scraper.py
   ```

## Outputs

- `quotes.json`: Structured JSON array of quote objects (`text`, `author`, `tags`).
- `quotes.txt`: Clean, human-readable text list of all scraped quotes.
- Console summary: Total quotes scraped, most quoted author, and most common tag.
