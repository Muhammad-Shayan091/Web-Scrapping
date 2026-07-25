"""
Web Scraping Project - Books to Scrape
CodeAlpha Internship

Scrapes all books from https://books.toscrape.com/ (all pages)
and saves the results to a CSV file.
"""

import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

# Star ratings on the site are written as words, not numbers
RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


def scrape_all_books():
    all_books = []
    page = 1

    while True:
        url = BASE_URL.format(page)
        response = requests.get(url)

        # The site returns 404 once we go past the last page
        if response.status_code != 200:
            print(f"Reached last page. Stopping at page {page - 1}.")
            break

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        if not books:
            break

        for book in books:
            print(book.prettify())
            title = book.find("h3").find("a")["title"]

            price_text = book.find("p", class_="price_color").text
            price = price_text.replace("£", "").replace("Â", "").strip()

            availability = book.find("p", class_="instock availability").text.strip()

            rating_word = book.find("p", class_="star-rating")["class"][1]
            rating = RATING_MAP.get(rating_word, None)

            # Book detail page link (useful for further scraping later)
            relative_link = book.find("a")["href"]
            book_url = "https://books.toscrape.com/catalogue/" + relative_link.replace("../../../", "")

            all_books.append({
                "Title": title,
                "Price (£)": price,
                "Availability": availability,
                "Rating": rating,
                "URL": book_url
            })

        print(f"Scraped page {page} ({len(books)} books)")
        page += 1
        time.sleep(0.5)  # polite delay so we don't hammer the server

    return all_books


def save_to_csv(books, filename="books.csv"):
    if not books:
        print("No books to save.")
        return

    fieldnames = ["Title", "Price (£)", "Availability", "Rating", "URL"]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

    print(f"\nSaved {len(books)} books to {filename}")


if __name__ == "__main__":
    books = scrape_all_books()
    save_to_csv(books)

