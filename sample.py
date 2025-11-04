# --------------------------------------------
# Web Scraping with Python: Requests + BeautifulSoup
# --------------------------------------------
# In web scraping, we fetch the HTML of web pages and parse it to extract data — 
# similar to using the browser's inspect tool.

# Libraries:
# - requests: for making HTTP requests from Python to fetch page HTML.
# - BeautifulSoup: for parsing and extracting data from the HTML.

import requests
from bs4 import BeautifulSoup

# Target URL
url = "https://www.hindustantimes.com/india-news/bihar-election-2025-live-updates-chunav-news-pm-modi-nitish-kumar-tejashwi-rjd-bjp-jdu-election-date-101762224294661.html"

# Simulate a browser request using headers
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# Fetch the webpage with and without headers
r1 = requests.get(url, headers=headers)
r2 = requests.get(url)

# Compare responses
# print(r1.status_code)  # Expected: 200 (Success)
# print(r2.status_code)  # Expected: 401 (Unauthorized)
print(r1.text[:500])  # Print the first 500 characters of the HTML

# Why headers matter:
# Many websites (like YouTube, Amazon, Instagram) block non-browser traffic.
# Headers help mimic a browser so the website "trusts" your request.

# Parse HTML with BeautifulSoup
soup = BeautifulSoup(r1.text, "lxml")

# "lxml" is a fast parser for interpreting HTML.
# Without it, BeautifulSoup falls back to the slower "html.parser".
print(soup)
