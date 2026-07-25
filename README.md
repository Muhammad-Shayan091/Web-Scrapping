<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=200&section=header&text=Books%20Web%20Scraper&fontSize=45&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=CodeAlpha%20Internship%20Project&descAlignY=55&descSize=18" width="100%"/>

<a href="https://books.toscrape.com/">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1000&color=6C63FF&center=true&vCenter=true&width=600&lines=Scraping+1000+books+from+books.toscrape.com;Extracting+Title%2C+Price%2C+Rating+%26+Stock+Status;Cleaning+%26+Exporting+to+CSV+and+Excel;Built+with+Python+%2B+BeautifulSoup+%F0%9F%90%8D" alt="Typing SVG" />
</a>

<br><br>

<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/BeautifulSoup4-Web%20Scraping-6C63FF?style=for-the-badge&logo=leaflet&logoColor=white"/>
<img src="https://img.shields.io/badge/Pandas-Data%20Cleaning-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/Openpyxl-Excel%20Export-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white"/>
<img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Internship-CodeAlpha-orange?style=for-the-badge"/>

</div>

<br>

## 📖 About The Project

This project scrapes **all 1,000 books** across **50 pages** of [books.toscrape.com](https://books.toscrape.com/) — a sandbox site built for practicing web scraping — and turns raw HTML into clean, structured, ready-to-use data.

It was built as part of the **CodeAlpha Web Scraping Internship Task**.

<div align="center">
<img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="500">
</div>

---

## ✨ Features

| 🔍 Scrape | 🧹 Clean | 📊 Export |
|:---:|:---:|:---:|
| Loops through all 50 pages automatically | Removes duplicates & fixes formatting | Saves to **CSV** |
| Handles pagination via HTTP status checks | Converts word-ratings (`Three`) → numbers (`3`) | Saves to formatted **Excel (.xlsx)** |
| Polite scraping with request delay | Adds `Price Category` (Budget/Mid/Premium) | Bold headers, currency format, auto-sized columns |
| Extracts book detail page URLs | Adds sequential `Book ID` | Frozen header row for easy scrolling |

---

## 🗂️ Project Structure

```
📦 book-scraper
 ┣ 📜 book_scraper.py          # Scrapes all pages → books.csv
 ┣ 📜 clean_books.py           # Cleans & arranges → books_cleaned.csv / .xlsx
 ┣ 📜 books.csv                # Raw scraped data
 ┣ 📜 books_cleaned.csv        # Final cleaned CSV
 ┣ 📜 books_cleaned.xlsx       # Final cleaned Excel file
 ┗ 📜 README.md                # You are here 
```

---

## ⚙️ How It Works

```mermaid
graph LR
    A[books.toscrape.com] -->|requests + BeautifulSoup| B[Raw HTML]
    B --> C[book_scraper.py]
    C --> D[books.csv]
    D --> E[clean_books.py]
    E --> F[books_cleaned.csv]
    E --> G[books_cleaned.xlsx]
```

---

## Getting Started

### 1️⃣ Install dependencies
```bash
pip install requests beautifulsoup4 pandas openpyxl
```

### 2️⃣ Scrape the data
```bash
python book_scraper.py
```

### 3️⃣ Clean & export
```bash
python clean_books.py
```

That's it — you'll get `books_cleaned.csv` and `books_cleaned.xlsx` ready to use. ✅

---

## 📋 Sample Output

| Book ID | Title | Price | Price Category | Rating | In Stock |
|---|---|---|---|---|---|
| 1 | A Light in the Attic | £51.77 | Premium | 3 | Yes |
| 2 | Tipping the Velvet | £53.74 | Premium | 1 | Yes |
| 3 | Soumission | £50.10 | Premium | 1 | Yes |
| 4 | Sharp Objects | £47.82 | Premium | 4 | Yes |
| 5 | Sapiens: A Brief History of Humankind | £54.23 | Premium | 5 | Yes |

---

## 🧠 Tech Stack

<div align="center">

<img src="https://img.shields.io/badge/-Python-3776Ab?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/-HTML5-217346?style=for-the-badge&logo=html5&logoColor=white"/>
<img src="https://img.shields.io/badge/-BeautifulSoup4-6c63FF?style=for-the-badge"/>
<img src="https://img.shields.io/badge/-Requests-000000?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/-Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/-Openpyxl-217346?style=for-the-badge"/>

</div>

---

## Notes

> `books.toscrape.com` is a demo site built for scraping practice, so the data (titles, prices, ratings) is randomly generated and not real book information.

---

<div align="center">

### 💼 CodeAlpha Internship — Data Science / Web Scraping Task

<img src="https://img.shields.io/badge/Made%20with-%E2%9D%A4-red?style=flat-square"/>
<img src="https://img.shields.io/badge/Python-Powered-blue?style=flat-square"/>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=100&section=footer" width="100%"/>

</div>
