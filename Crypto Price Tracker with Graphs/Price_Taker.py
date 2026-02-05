"""
 Challenge: Crypto Price Tracker with Graphs

Goal:
- Fetch live prices of the top 10 cryptocurrencies using CoinGecko's free public API
- Store prices in a CSV file with timestamp
- Generate a line graph for a selected coin over time (price vs. time)
- Repeatable — user can run this multiple times to log data over time

JSON handling, API usage, CSV storage, matplotlib graphing
"""
import os
import csv
from datetime import datetime
import requests
import matplotlib.pyplot as plt


API_URL = "https://api.coingecko.com/api/v3/coins/markets"

PARAMS = {
    'vs_currency': 'usd',
    'order': 'market_cap_desc',
    'per_page':10,
    'page':1,
    'sparkline':False
}

CSV_FILE = 'crypto_prices.csv'

def fetch_crypto_data():
    response = requests.get(API_URL, params=PARAMS)
    return response.json()

def save_to_csv(data):
    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["timestamp", "coin", "price"])
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for coin in data:
            writer.writerow([timestamp, coin["id"], coin['current_price']])
    print("✅ data saved to csv")


def plot_graph(coin_id):
    times = []
    prices = []

    with open(CSV_FILE, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["coin"] == coin_id:
                times.append(row['timestamp'])
                prices.append(float(row['price']))

    if not times:
        print(f"No data found for {coin_id}")
        return
    
    plt.figure(figsize=(10,5))
    plt.plot(times, prices, marker='o')
    plt.tight_layout()
    plt.grid()
    plt.show()


def main():
    print("Fetching live crypto data....")
    crypto_data = fetch_crypto_data()
    save_to_csv(crypto_data)

    print("-" * 30)
    for coin in crypto_data:
        print(f"{coin['id']} - ${coin['current_price']}")
    print("-" * 30)

    choice = input("Enter the coinname to get graph: ").strip().lower()

    if choice:
        plot_graph(choice)


if __name__ == "__main__":
    main()
# ============================================================
# 📘 REVISION NOTES: API PARAMS & SPARKLINE (CoinGecko)
# ============================================================

# ------------------------------------------------------------
# WHAT IS `params`?
# ------------------------------------------------------------
# `params` is a dictionary used to send QUERY PARAMETERS
# to an API request.

# Query parameters tell the API:
# - What data we want
# - How much data we want
# - In what format we want the data

# In requests:
# requests.get(URL, params=PARAMS)

# Python automatically converts `params` into URL query string.

# ------------------------------------------------------------
# EXAMPLE:
# ------------------------------------------------------------
# PARAMS = {
#     'vs_currency': 'usd',
#     'order': 'market_cap_desc',
#     'per_page': 10,
#     'page': 1,
#     'sparkline': False
# }

# This becomes (conceptually):
# ?vs_currency=usd&order=market_cap_desc&per_page=10&page=1&sparkline=false

# ------------------------------------------------------------
# WHY WE USE `params` (IMPORTANT):
# ------------------------------------------------------------
# - Makes API calls clean and readable
# - Avoids hardcoding long URLs
# - Easy to modify values
# - Best practice for API usage

# ------------------------------------------------------------
# MEANING OF EACH PARAMETER:
# ------------------------------------------------------------

# vs_currency = 'usd'
# → Prices returned in USD currency

# order = 'market_cap_desc'
# → Sort coins by market capitalization (highest first)

# per_page = 10
# → Number of coins returned per request (Top 10)

# page = 1
# → API pagination (first page of results)

# ------------------------------------------------------------
# WHAT IS `sparkline`?
# ------------------------------------------------------------
# Sparkline is a small price-history graph data
# returned inside the API response.

# Example sparkline data (if enabled):
# "sparkline_in_7d": {
#     "price": [43000, 43120, 42980, ...]
# }

# ------------------------------------------------------------
# WHY WE SET sparkline = False
# ------------------------------------------------------------
# - We do NOT need mini price-history data
# - We only need current price
# - Disabling sparkline:
#   • Reduces response size
#   • Improves performance
#   • Saves memory
#   • Makes JSON cleaner

# ------------------------------------------------------------
# WHAT HAPPENS IF sparkline = True
# ------------------------------------------------------------
# - API response becomes very large
# - Extra unnecessary data is downloaded
# - Slower API response
# - Not useful for CSV logging

# ------------------------------------------------------------
# EXAM DIFFERENCE (VERY IMPORTANT):
# ------------------------------------------------------------
# params → Controls WHAT data API sends
# sparkline → Controls EXTRA graph data in response

# ------------------------------------------------------------
# ONE-LINE EXAM ANSWERS:
# ------------------------------------------------------------
# params is used to pass query parameters to an API request.
# sparkline is optional mini price-history data returned by the API.

# ------------------------------------------------------------
# KEY EXAM KEYWORDS:
# ------------------------------------------------------------
# API
# Query Parameters
# JSON Response
# Pagination
# Performance Optimization
# Data Filtering
# ============================================================
