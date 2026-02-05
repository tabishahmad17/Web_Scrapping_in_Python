"""
depends on:
 - Day 7 of web scraping

Fetch crypto data every hour automatically

"""

import os
import csv
from datetime import datetime
import requests
import schedule
import time

folder = "crypto_data"

if not os.path.exists(folder):
    os.makedirs(folder)

API_URL = "https://api.coingecko.com/api/v3/coins/markets"

PARAMS = {
    'vs_currency': 'usd',
    'order': 'market_cap_desc',
    'per_page':10,
    'page':1,
    'sparkline':False
}

CSV_FILE = os.path.join(folder, "crypto_prices.csv")
def fetch_crypto_data():
    response = requests.get(API_URL, params=PARAMS)
    return response.json()

def save_to_csv(data):
    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, 'a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["timestamp", "coin", "price"])
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
        for coin in data:
            writer.writerow([timestamp, coin["id"], coin['current_price']])
    print("✅ data saved to csv")


def job():
    print("Fetching data hourly...")
    crypto_data = fetch_crypto_data()
    save_to_csv(crypto_data)

schedule.every().hour.at(":00").do(job)

while True:
    schedule.run_pending()
    time.sleep(60)

# ============================================================
# 📘 REVISION NOTES: SCHEDULING (WHAT CHANGED IN THIS CODE)
# ============================================================

# ------------------------------------------------------------
# MAIN CHANGE IN THIS VERSION:
# ------------------------------------------------------------
# Earlier:
# - Program ran ONCE manually
# - User had to execute script again to fetch new data

# Now:
# - Program runs AUTOMATICALLY every hour
# - Uses the `schedule` library
# - Acts like a simple background task / cron job

# ------------------------------------------------------------
# NEW LIBRARY USED:
# ------------------------------------------------------------
# schedule
# → Used to run tasks automatically at fixed time intervals

# time
# → Used to pause execution (sleep) between checks

# ------------------------------------------------------------
# WHAT IS `schedule`?
# ------------------------------------------------------------
# `schedule` is a Python library used to:
# - Run functions periodically
# - Automate tasks (hourly, daily, weekly, etc.)
# - Replace manual repeated execution

# ------------------------------------------------------------
# NEW FUNCTION ADDED: job()
# ------------------------------------------------------------
# job() contains the task to be repeated.
# It:
# - Fetches live crypto data
# - Saves it into CSV
# This function is executed by the scheduler automatically.

# ------------------------------------------------------------
# SCHEDULING LOGIC (IMPORTANT):
# ------------------------------------------------------------
# schedule.every().hour.at(":00").do(job)

# Meaning:
# - every() → repeat task
# - hour → every 1 hour
# - at(":00") → exactly at start of the hour
# - do(job) → function to execute

# Example run times:
# 10:00, 11:00, 12:00, 13:00 ...

# ------------------------------------------------------------
# WHY WE USE schedule INSTEAD OF LOOP:
# ------------------------------------------------------------
# - Cleaner and readable
# - Easy to change timing
# - Avoids manual sleep calculations
# - Industry-style task automation

# ------------------------------------------------------------
# INFINITE LOOP (VERY IMPORTANT):
# ------------------------------------------------------------
# while True:
#     schedule.run_pending()
#     time.sleep(60)

# Explanation:
# - run_pending() checks if any job is due
# - sleep(60) pauses for 1 minute
# - Prevents CPU overuse
# - Keeps program alive continuously

# ------------------------------------------------------------
# WHAT IS run_pending()?
# ------------------------------------------------------------
# - Executes scheduled jobs ONLY when their time has arrived
# - Does nothing if no job is scheduled at that moment

# ------------------------------------------------------------
# WHY sleep(60)?
# ------------------------------------------------------------
# - Checks schedule every 60 seconds
# - Enough accuracy for hourly tasks
# - Saves CPU resources

# ------------------------------------------------------------
# WHAT DID NOT CHANGE:
# ------------------------------------------------------------
# - API logic
# - params usage
# - CSV storage format
# - Data extraction

# ------------------------------------------------------------
# PRACTICAL USE CASE:
# ------------------------------------------------------------
# - Crypto price tracking
# - Stock price logging
# - Weather data collection
# - Any time-based automation

# ------------------------------------------------------------
# ONE-LINE EXAM ANSWER:
# ------------------------------------------------------------
# The schedule library is used to automatically run the data
# fetching and saving task every hour without manual execution.
# ============================================================
