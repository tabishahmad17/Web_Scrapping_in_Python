import requests
from bs4 import BeautifulSoup

URL = "https://en.wikipedia.org/wiki/Python_(programming_language)"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0 Safari/537.36"
}

def get_h2_headers(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"❌ Failed to fetch page:\n{e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    h2_tags = soup.find_all("h2")

    headers = []

    for tag in h2_tags:
        header_text = tag.get_text(strip=True)
        header_text = header_text.replace("[edit]", "")

        if header_text and header_text.lower() != "contents":
            headers.append(header_text)

    return headers


headers = get_h2_headers(URL)

print(f"\n✅ Total h2 section headers found: {len(headers)}\n")

print("🔹 First 10 section titles:\n")
for title in headers[:10]:
    print("-", title)


# ===================== REVISION NOTES =====================
# PURPOSE OF THIS FILE:
# - Scrape Wikipedia (public page)
# - Extract all <h2> section headings
# - Clean heading text by removing '[edit]'
# - Print total count + all headings
#
# IMPORTANT CONCEPTS TO REMEMBER:
#
# 1. User-Agent (HTTP Header)
#    - Sent with the HTTP request, NOT part of HTML
#    - Makes request look like a real browser
#    - Prevents 403 Forbidden error
#    - Does NOT share personal data (safe)
#
# 2. requests.get()
#    - Sends HTTP GET request to the URL
#    - timeout=10 prevents hanging request
#
# 3. response.raise_for_status()
#    - Raises exception for 4xx / 5xx errors
#    - Helps handle network errors gracefully
#
# 4. BeautifulSoup(response.text, "html.parser")
#    - Converts raw HTML into searchable object
#    - Allows finding tags like <h2>, <p>, <a>
#
# 5. soup.find_all("h2")
#    - Extracts ALL main section headings
#    - Wikipedia main topics use <h2>
#
# 6. tag.get_text(strip=True)
#    - Extracts only readable text
#    - Removes extra spaces and new lines
#
# 7. '[edit]' removal
#    - Wikipedia adds '[edit]' inside headings
#    - Cleaned using replace("[edit]", "")
#
# 8. Filtering logic
#    - Ignore empty headings
#    - Ignore 'Contents' section
#
# 9. enumerate(headers, start=1)
#    - Adds numbering while printing output
#
# QUICK MEMORY:
# <h2>  → Main sections
# <h3>  → Subsections
# Headers ≠ HTML <header> tag
#
# INTERVIEW LINE:
# "Used Requests and BeautifulSoup to scrape and clean
#  Wikipedia section headers with proper HTTP headers."
# =========================================================
