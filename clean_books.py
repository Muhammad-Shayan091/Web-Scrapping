"""
Cleans and arranges the scraped books.csv data.

Cleaning steps:
- Trim whitespace from text fields
- Round prices to 2 decimals
- Convert Availability to a clean Yes/No "In Stock" column
- Add a Price Category column (Budget / Mid-range / Premium)
- Add a sequential Book ID
- Sort alphabetically by Title
- Reorder columns logically

Outputs:
- books_cleaned.csv
- books_cleaned.xlsx (formatted: bold header, currency format, autofit columns, frozen header row)
"""

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

INPUT_FILE = "books.csv"
CSV_OUTPUT = "books_cleaned.csv"
XLSX_OUTPUT = "books_cleaned.xlsx"


def price_category(price):
    if price < 20:
        return "Budget"
    elif price < 40:
        return "Mid-range"
    else:
        return "Premium"


def clean_data():
    df = pd.read_csv(INPUT_FILE)

    # Trim whitespace
    df["Title"] = df["Title"].str.strip()
    df["Availability"] = df["Availability"].str.strip()

    # Rename price column to something CSV-safe/consistent, round to 2dp
    df = df.rename(columns={"Price (£)": "Price"})
    df["Price"] = df["Price"].astype(float).round(2)

    # Clean availability into a simple Yes/No field
    df["In Stock"] = df["Availability"].apply(lambda x: "Yes" if "in stock" in x.lower() else "No")
    df = df.drop(columns=["Availability"])

    # Rating already numeric (1-5); make sure it's an int
    df["Rating"] = df["Rating"].astype(int)

    # Add price category
    df["Price Category"] = df["Price"].apply(price_category)

    # Drop exact duplicate rows, if any
    df = df.drop_duplicates(subset=["Title", "URL"])

    # Sort alphabetically by title for an "arranged" look
    df = df.sort_values("Title").reset_index(drop=True)

    # Add a clean sequential ID
    df.insert(0, "Book ID", range(1, len(df) + 1))

    # Final column order
    df = df[["Book ID", "Title", "Price", "Price Category", "Rating", "In Stock", "URL"]]

    return df


def save_csv(df):
    df.to_csv(CSV_OUTPUT, index=False, encoding="utf-8-sig")
    print(f"Saved {CSV_OUTPUT}")


def save_xlsx(df):
    df.to_excel(XLSX_OUTPUT, index=False, sheet_name="Books")

    wb = load_workbook(XLSX_OUTPUT)
    ws = wb["Books"]

    header_font = Font(name="Arial", bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    body_font = Font(name="Arial")

    # Style header row
    for cell in ws[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")

    # Style body + currency format on Price column
    price_col_idx = df.columns.get_loc("Price") + 1
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        for cell in row:
            cell.font = body_font
            if cell.column == price_col_idx:
                cell.number_format = '"£"#,##0.00'

    # Autofit column widths (approx, based on content length)
    for col_cells in ws.columns:
        length = max(len(str(cell.value)) for cell in col_cells)
        col_letter = get_column_letter(col_cells[0].column)
        ws.column_dimensions[col_letter].width = min(length + 3, 60)

    # Freeze header row
    ws.freeze_panes = "A2"

    wb.save(XLSX_OUTPUT)
    print(f"Saved {XLSX_OUTPUT}")


if __name__ == "__main__":
    df = clean_data()
    print(f"Cleaned data: {len(df)} rows")
    save_csv(df)
    save_xlsx(df)
