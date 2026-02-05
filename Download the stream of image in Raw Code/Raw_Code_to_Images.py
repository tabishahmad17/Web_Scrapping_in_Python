"""
 Challenge: Download Cover Images of First 10 Books

Goal:
- Visit https://books.toscrape.com/
- Scrape the first 10 books listed on the homepage
- For each book, extract:
  • Title
  • Image URL

Then:
- Download each image
- Save it to a local `images/` folder with the filename as the book title (sanitized)

Example:
 Title: "A Light in the Attic"
 Saved as: images/A_Light_in_the_Attic.jpg

Bonus:
- Handle invalid filename characters
- Show download progress
"""
import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re

BASE_URL = "https://books.toscrape.com/"
IMAGE_DIR = "images"

def sanitize_filename(title):
    return re.sub(r'[^\w\-_. ]', '', title).replace(" ", "_")

def download_image(img_url, filename):
    try:
        response = requests.get(img_url, stream=True, timeout=10)
        response.raise_for_status()
        with open(filename, 'wb') as f:
            for chunk in response.iter_content(8192):
                f.write(chunk)
    except Exception as e:
        print(f"Failed to download {filename} - {e}")


def scrape_and_download_images():
    url = BASE_URL
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.select("article.product_pod")[:10]

    if not os.path.exists(IMAGE_DIR):
        os.makedirs(IMAGE_DIR)

    for book in books:
        title = book.h3.a['title']
        relative_img = book.find("img")["src"]
        img_url = urljoin(BASE_URL, relative_img)
        print(f"url - {img_url}")

        filename = sanitize_filename(title) + ".jpg"
        filepath = os.path.join(IMAGE_DIR, filename)
        print(f"filepath - {filepath}")

        print(f"Downloading: {title}")
        download_image(img_url, filepath)
    print("All 10 books covers downloaded to images/")

if __name__ == "__main__":
    scrape_and_download_images()

# ============================================================
# 📘 IMAGE DOWNLOAD SCRAPER – IMPORTANT REVISION NOTES
# ============================================================

# AIM:
# - Scrape first 10 books from Books To Scrape website
# - Extract book title and cover image URL
# - Download images and save them locally
# - Use book title as image filename (sanitized)
# - Show download progress
# - Handle errors safely

# ------------------------------------------------------------
# IMPORTANT LIBRARIES USED:
# ------------------------------------------------------------
# requests
# → Used to send HTTP requests and download images

# BeautifulSoup (bs4)
# → Used to parse HTML and extract elements

# urllib.parse.urljoin
# → Used to convert relative image URLs into absolute URLs

# os
# → Used for directory creation and file path handling

# re (Regular Expressions)
# → Used to clean book titles for safe filenames

# ------------------------------------------------------------
# HTML STRUCTURE (IMPORTANT):
# ------------------------------------------------------------
# Each book is inside:
# <article class="product_pod">

# Book title is inside:
# <h3><a title="Book Title"></a></h3>

# Book image is inside:
# <img src="relative_image_path">

# ------------------------------------------------------------
# WHY FILENAME SANITIZATION IS NEEDED:
# ------------------------------------------------------------
# Book titles may contain characters not allowed in filenames
# Examples of invalid characters:
# / \ : * ? " < > |

# Sanitization removes invalid characters
# Spaces are replaced with underscores

# Example:
# "A Light in the Attic" → A_Light_in_the_Attic.jpg

# ------------------------------------------------------------
# REGEX USED IN SANITIZATION:
# ------------------------------------------------------------
# r'[^\w\-_. ]'
# → Removes any character that is NOT:
#   - Letter or number
#   - Underscore (_)
#   - Hyphen (-)
#   - Dot (.)
#   - Space

# ------------------------------------------------------------
# IMAGE DOWNLOAD LOGIC:
# ------------------------------------------------------------
# stream=True
# → Downloads file gradually instead of all at once
# → Saves memory and improves performance

# iter_content(8192)
# → Downloads file in chunks (8 KB at a time)
# → Each chunk is written immediately to disk

# ------------------------------------------------------------
# WHAT IS A CHUNK:
# ------------------------------------------------------------
# A chunk is a small piece of data
# Large files are downloaded in chunks
# Prevents high RAM usage and program crash

# ------------------------------------------------------------
# WHY urljoin IS IMPORTANT:
# ------------------------------------------------------------
# Image URLs are relative (not full)
# Example:
# ../../media/cache/xx.jpg

# urljoin converts relative path into full URL
# Required for correct image download

# ------------------------------------------------------------
# ERROR HANDLING:
# ------------------------------------------------------------
# try-except block is used while downloading images
# Prevents program crash if:
# - Image not found
# - Network error
# - Timeout error

# ------------------------------------------------------------
# DIRECTORY HANDLING:
# ------------------------------------------------------------
# os.path.exists()
# → Checks if images folder exists

# os.makedirs()
# → Creates images folder if not present

# ------------------------------------------------------------
# PROGRAM FLOW:
# ------------------------------------------------------------
# 1. Fetch homepage HTML
# 2. Parse HTML using BeautifulSoup
# 3. Select first 10 books
# 4. Extract title and image URL
# 5. Sanitize filename
# 6. Download image in chunks
# 7. Save image to images/ folder

# ------------------------------------------------------------
# KEY EXAM KEYWORDS:
# ------------------------------------------------------------
# Web Scraping
# HTML Parsing
# CSS Selectors
# Image Downloading
# stream=True
# Chunks
# Filename Sanitization
# Error Handling
# URL Joining
# File Handling

# ------------------------------------------------------------
# ONE-LINE EXAM ANSWER:
# ------------------------------------------------------------
# This program scrapes the first 10 books from Books To Scrape,
# extracts cover image URLs, safely downloads images in chunks,
# sanitizes filenames, and stores them locally.
# ============================================================
