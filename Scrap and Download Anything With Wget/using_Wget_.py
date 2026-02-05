"""
 Challenge: Download Cover Images Using wget

Goal:
- Scrape https://books.toscrape.com/
- Collect the first 10 books on the homepage
- Extract the title and image URL for each book
- Use the `wget` library to download and save images in a folder called 'images/'
- Use book titles (sanitized) as image filenames

Bonus:
- Add progress for each download
- Ensure folder is created if it doesn't exist
"""

import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import re
import wget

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
        # download_image(img_url, filepath)
        wget.download(img_url, filepath)
    print("All 10 books covers downloaded to images/")

if __name__ == "__main__":
    scrape_and_download_images()

# ============================================================
# 📘 WHAT IS wget? (IMPORTANT REVISION NOTES)
# ============================================================

# wget is an EXTERNAL Python library used to DOWNLOAD files
# directly from a URL and save them to the local system.

# wget is NOT a built-in module.
# It must be installed using:
# pip install wget

# ------------------------------------------------------------
# WHY WE USE wget:
# ------------------------------------------------------------
# - To download files (images, videos, PDFs, etc.)
# - It simplifies downloading into ONE LINE of code
# - It automatically:
#   • Sends HTTP request
#   • Downloads file
#   • Saves file to disk
#   • Shows download progress bar

# ------------------------------------------------------------
# BASIC SYNTAX:
# ------------------------------------------------------------
# wget.download(URL, FILEPATH)

# Example:
# wget.download(img_url, "images/book.jpg")

# ------------------------------------------------------------
# WHAT wget DOES INTERNALLY (HIDDEN FROM US):
# ------------------------------------------------------------
# - Handles streaming
# - Handles chunks
# - Writes binary data to file
# - Manages progress display

# (All things we manually did using requests + chunks)

# ------------------------------------------------------------
# ADVANTAGE OF wget:
# ------------------------------------------------------------
# - Very simple to use
# - Less code
# - Built-in progress bar
# - Good for quick scripts

# ------------------------------------------------------------
# DISADVANTAGE OF wget:
# ------------------------------------------------------------
# - Less control compared to requests
# - Not suitable for:
#   • Authentication
#   • Custom headers
#   • Advanced error handling

# ------------------------------------------------------------
# WHEN TO USE wget:
# ------------------------------------------------------------
# - Simple file downloads
# - Images from public URLs
# - Practice and demo projects

# ------------------------------------------------------------
# WHEN NOT TO USE wget:
# ------------------------------------------------------------
# - When login is required
# - When cookies or headers are needed
# - When retry logic is required

# ------------------------------------------------------------
# DIFFERENCE (EXAM READY):
# ------------------------------------------------------------
# requests + chunks  → manual, more control
# wget              → automatic, simple

# ------------------------------------------------------------
# ONE-LINE EXAM ANSWER:
# ------------------------------------------------------------
# wget is a Python library used to download files from URLs
# easily with a single function call and automatic progress.
# ============================================================




