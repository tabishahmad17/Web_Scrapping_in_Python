"""
 Challenge: Hacker News Top Posts Scraper

Build a Python script that:
1. Fetches the HN homepage (news.ycombinator.com).
2. Extracts the top 20 post titles and URLs.
3. Saves the results into a CSV file (`hn_top20.csv`) with columns:
   - Title
   - URL
4. Handles network errors and uses a clean CSV structure.
"""
import csv
import requests
from bs4 import BeautifulSoup

HN_URL = "https://news.ycombinator.com/"
CSV_FILE = "hn_top20.csv"


def fetch_top_post():
    try:
        response = requests.get(HN_URL, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Network error \n {e}")
        return []
    
    soup = BeautifulSoup(response.text, "html.parser")
    post_links = soup.select("span.titleline > a")
    # print(post_links)

    posts = []
    for link in post_links[:20]:
        title = link.text.strip()
        url = link.get("href").strip()
        # print(f"{title} \n {url} \n\n")
        posts.append({"title": title, "url": url})

    return posts


def save_to_csv(posts):
    if not posts:
        print("Noting to save")
        return
    
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "url"])
        writer.writeheader()
        writer.writerows(posts)

    print(f"✅ Saved Hacker News to {CSV_FILE}")



def main():
    print("Scrapping the HN portal....")
    posts = fetch_top_post()      
    print("Collected all data...")
    save_to_csv(posts)

if __name__ == "__main__":
    main()

# ============================================================
# 📘 HACKER NEWS TOP POSTS SCRAPER – EXAM REVISION NOTES
# ============================================================

# AIM OF THE PROGRAM:
# - To fetch Hacker News homepage
# - To scrape top 20 news posts
# - To extract Title and URL of each post
# - To store the data into a CSV file
# - To handle network errors safely

# ------------------------------------------------------------
# LIBRARIES USED:
# ------------------------------------------------------------
# requests  → Used to send HTTP GET request to a website
# BeautifulSoup (bs4) → Used to parse HTML content
# csv → Used to write extracted data into CSV file

# ------------------------------------------------------------
# CONSTANTS:
# ------------------------------------------------------------
# HN_URL   → Stores Hacker News website URL
# CSV_FILE → Stores output CSV file name
# Constants improve readability and easy modification

# ------------------------------------------------------------
# FUNCTION: fetch_top_post()
# ------------------------------------------------------------
# PURPOSE:
# - Fetch Hacker News webpage
# - Parse HTML content
# - Extract top 20 post titles and URLs
# - Return data as a list of dictionaries

# ------------------------------------------------------------
# NETWORK REQUEST:
# ------------------------------------------------------------
# requests.get() is used to fetch webpage data
# timeout=10 prevents infinite waiting
# raise_for_status() checks HTTP status codes
# Handles errors like:
# - No internet
# - Timeout
# - Server error (404, 500)

# ------------------------------------------------------------
# ERROR HANDLING:
# ------------------------------------------------------------
# try-except block is used
# Prevents program crash
# Returns empty list if error occurs

# ------------------------------------------------------------
# PARSING:
# ------------------------------------------------------------
# Parsing means converting raw HTML into structured format
# BeautifulSoup creates a parse tree of HTML
# html.parser is Python’s built-in parser

# ------------------------------------------------------------
# CSS SELECTOR:
# ------------------------------------------------------------
# soup.select("span.titleline > a")
# Selects all <a> tags inside <span class="titleline">
# Used to extract post titles and URLs

# ------------------------------------------------------------
# SLICING:
# ------------------------------------------------------------
# post_links[:20]
# Extracts only first 20 posts
# Syntax: list[start:end]
# start is inclusive, end is exclusive

# ------------------------------------------------------------
# DATA EXTRACTION:
# ------------------------------------------------------------
# .text → extracts visible text from HTML tag
# .get("href") → extracts link URL
# .strip() → removes extra spaces

# ------------------------------------------------------------
# DATA STRUCTURE USED:
# ------------------------------------------------------------
# List of dictionaries
# Example:
# [
#   {"title": "Post Title", "url": "Post URL"},
#   {"title": "Post Title", "url": "Post URL"}
# ]

# ------------------------------------------------------------
# FUNCTION: save_to_csv(posts)
# ------------------------------------------------------------
# PURPOSE:
# - Save extracted data into CSV file

# ------------------------------------------------------------
# CSV FILE HANDLING:
# ------------------------------------------------------------
# csv.DictWriter is used
# fieldnames define column headers
# writeheader() writes column names
# writerows() writes all data rows
# utf-8 encoding supports special characters

# ------------------------------------------------------------
# EMPTY DATA CHECK:
# ------------------------------------------------------------
# if not posts:
# Prevents writing empty CSV file

# ------------------------------------------------------------
# MAIN FUNCTION:
# ------------------------------------------------------------
# Controls program flow
# Calls:
# - fetch_top_post()
# - save_to_csv()

# ------------------------------------------------------------
# PROGRAM ENTRY POINT:
# ------------------------------------------------------------
# if __name__ == "__main__":
# Ensures code runs only when executed directly
# Prevents auto-execution when imported

# ------------------------------------------------------------
# OUTPUT:
# ------------------------------------------------------------
# CSV file created: hn_top20.csv
# Columns:
# - Title
# - URL
# Contains top 20 Hacker News posts

# ------------------------------------------------------------
# KEY EXAM KEYWORDS:
# ------------------------------------------------------------
# Web Scraping
# HTTP GET Request
# HTML Parsing
# CSS Selector
# List Slicing
# Error Handling (try-except)
# CSV File Handling

# ------------------------------------------------------------
# ONE-LINE EXAM ANSWER:
# ------------------------------------------------------------
# This program scrapes top 20 Hacker News posts using Python,
# parses HTML with BeautifulSoup, handles network errors,
# and stores the data in a CSV file.
# ============================================================
