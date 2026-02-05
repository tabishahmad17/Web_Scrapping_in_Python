"""
 Challenge: Quote of the Day Image Maker

Goal:
- Scrape random quotes from https://quotes.toscrape.com/
- Extract quote text and author for the first 5 quotes
- Create an image for each quote using PIL
- Save images in 'quotes/' directory using filenames like quote_1.png, quote_2.png, etc.


"""
import os
import requests
import textwrap
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw, ImageFont

BASE_URL = "https://quotes.toscrape.com/"
OUTPUT_DIR = "quotes"

def fetch_quotes():
    response = requests.get(BASE_URL)
    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.select("div.quote")

    quote_data = []

    for q in quotes[:5]:
        text = q.find("span", class_="text").text.strip("“”")
        author = q.find("small", class_="author").text

        quote_data.append((text, author))

    return quote_data

def create_image(text, author, index):
    width, height = 800, 400
    backgroud_color = "#f8d77f"
    text_color = "#262626"

    image = Image.new("RGB", (width, height), backgroud_color)
    draw = ImageDraw.Draw(image)

    font = ImageFont.load_default()
    author_font = ImageFont.load_default()

    wrapped = textwrap.fill(text, width=60)
    author_text = f"- {author}"

    y_text = 60
    draw.text((40, y_text), wrapped, font=font, fill=text_color)
    y_text += wrapped.count('\n') * 15 + 40
    draw.text((500, y_text), author_text, font=font, fill=text_color)

    # save image
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    filename = os.path.join(OUTPUT_DIR, f"quote_{index+1}.png")
    image.save(filename)
    print(f"✅ saved: {filename}")


def main():
    quotes = fetch_quotes()
    for idx, (text, author) in enumerate(quotes):
        create_image(text, author, idx)

if __name__ == "__main__":
    main()

# ============================================================
# 📘 IMPORTANT REVISION TOPICS – WEB SCRAPING & IMAGE PROJECTS
# ============================================================

# ------------------------------------------------------------
# 1️⃣ WEB SCRAPING BASICS
# ------------------------------------------------------------
# Web scraping means extracting data from websites automatically.
# Tools used:
# - requests → fetch webpage
# - BeautifulSoup → parse HTML
# - CSS selectors → select required elements

# ------------------------------------------------------------
# 2️⃣ HTTP REQUESTS (requests library)
# ------------------------------------------------------------
# requests.get(url)
# → Sends HTTP GET request to fetch webpage
# response.text → HTML content of page
# response.raise_for_status() → checks HTTP errors (404, 500)

# ------------------------------------------------------------
# 3️⃣ HTML PARSING
# ------------------------------------------------------------
# BeautifulSoup converts raw HTML into structured format.
# Allows searching tags using:
# - find()
# - find_all()
# - select()
# - select_one()

# ------------------------------------------------------------
# 4️⃣ CSS SELECTORS (VERY IMPORTANT)
# ------------------------------------------------------------
# Examples:
# "div.quote" → selects div with class quote
# "article.product_pod" → selects book container
# "h3 > a" → selects anchor inside h3
# "li.next > a" → selects pagination next link

# ------------------------------------------------------------
# 5️⃣ DATA EXTRACTION
# ------------------------------------------------------------
# .text → extracts visible text
# .get("href") → extracts link URL
# .get("src") → extracts image URL
# .strip() → removes extra spaces or symbols

# ------------------------------------------------------------
# 6️⃣ RELATIVE vs ABSOLUTE URL
# ------------------------------------------------------------
# Relative URL → incomplete path (page-2.html)
# Absolute URL → full path (https://site.com/page-2.html)
# urljoin() is used to convert relative URLs into absolute URLs.

# ------------------------------------------------------------
# 7️⃣ PAGINATION LOGIC
# ------------------------------------------------------------
# Websites use "Next" button for multiple pages.
# We:
# - find next page link
# - extract href
# - convert to absolute URL
# - loop until condition is met

# ------------------------------------------------------------
# 8️⃣ ERROR HANDLING (try–except)
# ------------------------------------------------------------
# Used to prevent program crash.
# Handles:
# - network errors
# - timeout errors
# - missing data
# Very important for real-world scraping.

# ------------------------------------------------------------
# 9️⃣ DATA STRUCTURES USED
# ------------------------------------------------------------
# List → stores multiple records
# Tuple → stores fixed pair (text, author)
# Dictionary → stores structured data {key: value}

# ------------------------------------------------------------
# 🔟 WHY TUPLE IS USED (Quotes Project)
# ------------------------------------------------------------
# Tuples are immutable (cannot change).
# Quote and author form a fixed pair.
# Prevents accidental modification.
# Uses less memory than list.

# ------------------------------------------------------------
# 1️⃣1️⃣ IMAGE SCRAPING
# ------------------------------------------------------------
# Images are inside <img> tag.
# Image path is stored in src attribute.
# src usually contains relative URL.
# Must be converted using urljoin().

# ------------------------------------------------------------
# 1️⃣2️⃣ FILE DOWNLOADING METHODS
# ------------------------------------------------------------
# Method 1: requests + stream + chunks
# - More control
# - Better for learning

# Method 2: wget
# - One-line download
# - Built-in progress bar
# - Less control but very simple

# ------------------------------------------------------------
# 1️⃣3️⃣ stream=True & CHUNKS
# ------------------------------------------------------------
# stream=True → downloads file gradually
# Chunks → small pieces of data
# Prevents high memory usage
# Used for images, videos, large files

# ------------------------------------------------------------
# 1️⃣4️⃣ FILENAME SANITIZATION
# ------------------------------------------------------------
# Book titles may contain invalid filename characters.
# Regex is used to remove unsafe characters.
# Spaces are replaced with underscores.
# Prevents OS file errors.

# ------------------------------------------------------------
# 1️⃣5️⃣ IMAGE GENERATION (PIL / Pillow)
# ------------------------------------------------------------
# Image.new() → creates blank image
# ImageDraw.Draw() → draw text
# ImageFont → load font
# textwrap.fill() → wraps long text
# Used to generate quote images.

# ------------------------------------------------------------
# 1️⃣6️⃣ DIRECTORY HANDLING
# ------------------------------------------------------------
# os.path.exists() → checks folder
# os.makedirs() → creates folder
# Prevents file save errors.

# ------------------------------------------------------------
# 1️⃣7️⃣ PROGRAM ENTRY POINT
# ------------------------------------------------------------
# if __name__ == "__main__":
# Ensures script runs only when executed directly.

# ------------------------------------------------------------
# 1️⃣8️⃣ COMMON EXAM KEYWORDS
# ------------------------------------------------------------
# Web Scraping
# HTML Parsing
# CSS Selectors
# Pagination
# Error Handling
# Relative URL
# Absolute URL
# Chunk Downloading
# Filename Sanitization
# Image Processing

# ------------------------------------------------------------
# 1️⃣9️⃣ ONE-LINE EXAM SUMMARY
# ------------------------------------------------------------
# These programs scrape data from websites, safely extract text
# and images, handle errors, and store results as files or images.
# ============================================================
