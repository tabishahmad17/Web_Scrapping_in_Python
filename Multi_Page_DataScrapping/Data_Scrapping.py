"""
 Challenge: Scrape Books To Scrape (70 Books)

Goal:
- Visit https://books.toscrape.com/
- Scrape each book's:
  • Title 
  • Price 

You must:
- Crawl through multiple pages using the "next" button until you collect 70 books.
- Save the data to a JSON file: books_data.json
- Handle network errors gracefully.

Bonus:
- Track how many books scraped
- Print progress as you collect pages
"""


import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"
START_PAGE = "catalogue/page-1.html"
OUTPUT_PAGE = "books_data.json"
TARGET_COUNT = 70

def scrape_page(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print("Failed to fetch url")
        return [], None
    
    soup = BeautifulSoup(response.text, "html.parser")
    books = []

    for article in soup.select("article.product_pod"):
        title_tag = article.select_one("h3 > a")
        title = title_tag.get("title")
        price = article.select_one("p.price_color").text.strip()
        price = price.replace("£", "$")
        # print(f"{title} - {price}")
        books.append({"title":title, "price":price})
        price = price.replace("£", "$")

   

    next_link = soup.select_one("li.next > a")
    next_url = urljoin(url, next_link.get("href")) if next_link else None

    return books, next_url


def main():
    collected = []
    current_url = urljoin(BASE_URL, START_PAGE)

    while len(collected) < TARGET_COUNT and current_url:
        print(f"Scrapping: {current_url}")
        books, next_url = scrape_page(current_url)
        collected.extend(books)
        current_url = next_url

    collected = collected[:TARGET_COUNT]
    print(f"scrapped {len(collected)} books")

    with open(OUTPUT_PAGE, "w", encoding="utf-8") as f:
        json.dump(collected, f, indent=2)

    print(f"Data save to {OUTPUT_PAGE}")


if __name__ == "__main__":
    main()

# ============================================================
# 📘 BOOKS TO SCRAPE (70 BOOKS) – EXAM / MMG REVISION NOTES
# ============================================================

# AIM OF THE PROGRAM:
# - Visit https://books.toscrape.com/
# - Scrape book details from multiple pages
# - Extract:
#     • Book Title
#     • Book Price
# - Crawl pages using the "Next" button
# - Collect exactly 70 books
# - Save the data into a JSON file
# - Handle network errors safely
# - Print progress while scraping

# ------------------------------------------------------------
# LIBRARIES USED:
# ------------------------------------------------------------
# requests
# → Used to send HTTP GET requests to fetch webpage data

# BeautifulSoup (bs4)
# → Used to parse and extract HTML elements

# json
# → Used to store scraped data in JSON format

# urljoin (from urllib.parse)
# → Used to combine base URL with relative links
# → Helps in pagination (next page navigation)

# ------------------------------------------------------------
# CONSTANTS USED:
# ------------------------------------------------------------
# BASE_URL
# → Stores the main website URL

# START_PAGE
# → Starting page for scraping (page-1.html)

# OUTPUT_PAGE
# → Name of output JSON file

# TARGET_COUNT
# → Number of books to scrape (70)

# ------------------------------------------------------------
# FUNCTION: scrape_page(url)
# ------------------------------------------------------------
# PURPOSE:
# - Fetch a single page
# - Parse HTML content
# - Extract book title and price
# - Find the next page URL
# - Return:
#     • List of books
#     • Next page URL

# ------------------------------------------------------------
# NETWORK REQUEST:
# ------------------------------------------------------------
# requests.get(url, timeout=10)
# → Sends HTTP request to the page
# → timeout prevents infinite waiting

# raise_for_status()
# → Checks HTTP status codes
# → Raises error for 404, 500, etc.

# ------------------------------------------------------------
# ERROR HANDLING:
# ------------------------------------------------------------
# try-except block is used
# Handles:
# - No internet
# - Timeout
# - Invalid URL
# Returns empty list and None on failure
# Prevents program crash

# ------------------------------------------------------------
# PARSING HTML:
# ------------------------------------------------------------
# BeautifulSoup(response.text, "html.parser")
# → Converts raw HTML into structured format
# → Allows easy searching of HTML elements

# ------------------------------------------------------------
# BOOK DATA EXTRACTION:
# ------------------------------------------------------------
# article.product_pod
# → Each book is inside <article> tag with class product_pod

# h3 > a
# → Contains book title inside title attribute

# p.price_color
# → Contains book price text

# ------------------------------------------------------------
# DATA CLEANING:
# ------------------------------------------------------------
# .get("title")
# → Extracts title attribute

# .text.strip()
# → Extracts text and removes extra spaces

# ------------------------------------------------------------
# DATA STRUCTURE USED:
# ------------------------------------------------------------
# List of dictionaries
# Example:
# [
#   {"title": "Book Name", "price": "£51.77"},
#   {"title": "Book Name", "price": "£45.17"}
# ]

# ------------------------------------------------------------
# PAGINATION (NEXT PAGE HANDLING):
# ------------------------------------------------------------
# li.next > a
# → Selects "Next" button link

# urljoin(current_url, href)
# → Converts relative URL into absolute URL
# → Required for correct page navigation

# ------------------------------------------------------------
# MAIN FUNCTION:
# ------------------------------------------------------------
# Controls overall program flow

# Steps:
# 1. Start from page-1
# 2. Call scrape_page()
# 3. Collect book data
# 4. Move to next page
# 5. Repeat until 70 books are collected
# 6. Stop if no next page exists

# ------------------------------------------------------------
# LOOP CONDITION:
# ------------------------------------------------------------
# while len(collected) < TARGET_COUNT and current_url:
# → Ensures:
#   • Scraping stops after 70 books
#   • Stops if no next page is found

# ------------------------------------------------------------
# PROGRESS TRACKING:
# ------------------------------------------------------------
# Prints current page being scraped
# Prints total number of books scraped
# Useful for debugging and monitoring progress

# ------------------------------------------------------------
# JSON FILE HANDLING:
# ------------------------------------------------------------
# json.dump(data, file, indent=2)
# → Saves data in readable JSON format
# → indent=2 improves readability

# ------------------------------------------------------------
# PROGRAM ENTRY POINT:
# ------------------------------------------------------------
# if __name__ == "__main__":
# → Ensures script runs only when executed directly
# → Prevents execution during import

# ------------------------------------------------------------
# OUTPUT:
# ------------------------------------------------------------
# File created: books_data.json
# Contains:
# - Title of book
# - Price of book
# Total records: 70 books

# ------------------------------------------------------------
# KEY EXAM KEYWORDS:
# ------------------------------------------------------------
# Web Scraping
# Pagination
# HTML Parsing
# CSS Selectors
# Error Handling (try-except)
# JSON File Handling
# URL Joining
# Data Collection Loop

# ------------------------------------------------------------
# ONE-LINE EXAM ANSWER:
# ------------------------------------------------------------
# This program scrapes 70 books from Books To Scrape website
# by crawling multiple pages, extracts title and price,
# handles errors, and stores the data in a JSON file.
# ============================================================
# ------------------------------------------------------------# ------------------------------------------------------------
# METHOD 2 (REVISION ONLY – REAL CONVERSION, NOT USED)
# ------------------------------------------------------------

# REAL CURRENCY CONVERSION (GBP → USD)
# Steps:
# 1. Remove £ symbol
# 2. Convert price to float
# 3. Multiply by exchange rate
# 4. Format result with $ symbol

# Example (for understanding only):

# GBP_TO_USD = 1.27  # Example exchange rate (can change daily)
# gbp_price = float(price.replace("£", ""))
# usd_price = gbp_price * GBP_TO_USD
# usd_price = f"${usd_price:.2f}"

# NOTE:
# - Real conversion requires updated exchange rates
# - Scraper only collects data; conversion is extra logic
# - For exams and practice, method 1 is acceptable

