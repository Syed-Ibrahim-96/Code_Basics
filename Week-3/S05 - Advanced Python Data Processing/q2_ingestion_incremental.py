
"""
Q2 - Pagination and Incremental Data Ingestion
Booknest - Advanced Python Data Processing

Part 1: Full load using pagination.
Part 2: Incremental load using a publish-year watermark.

Uses get_books() from Q1.
"""

import json
from pathlib import Path

from q1_api_integration import get_books


# --------------------------------------------------
# Configuration
# --------------------------------------------------

SUBJECT = "python"

MAX_PAGES = 5

WATERMARK_FILE = Path(__file__).with_name("watermark.json")


# --------------------------------------------------
# Full Load - Pagination
# --------------------------------------------------

def fetch_all_books(subject, max_pages=MAX_PAGES):
    """
    Fetch books from multiple API pages.

    Stop when:
    1. An empty page is returned.
    2. The maximum page limit is reached.

    Returns:
        List containing all retrieved books.
    """

    all_books = []

    for page in range(1, max_pages + 1):

        print(f"Fetching page {page}...")

        books = get_books(subject, page)

        # Stop if the API returns an empty page
        if not books:
            print("No more books available. Stopping pagination.")
            break

        all_books.extend(books)

        print(f"Books retrieved from page {page}: {len(books)}")

    return all_books


# --------------------------------------------------
# Watermark Calculation
# --------------------------------------------------

def calculate_watermark(books):
    """
    Identify the newest publication year.

    Returns:
        Maximum first_publish_year.
    """

    publish_years = [
        book["first_publish_year"]
        for book in books
        if isinstance(book.get("first_publish_year"), int)
        and not isinstance(book.get("first_publish_year"), bool)
    ]

    if not publish_years:
        return None

    return max(publish_years)


# --------------------------------------------------
# Save Watermark
# --------------------------------------------------

def save_watermark(watermark):
    """
    Persist the watermark in a JSON file.
    """

    data = {
        "subject": SUBJECT,
        "last_publish_year": watermark
    }

    with open(WATERMARK_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"Watermark saved: {watermark}")


# --------------------------------------------------
# Load Watermark
# --------------------------------------------------

def load_watermark():
    """
    Read the previously saved watermark.

    Returns:
        Stored publication year or None.
    """

    try:
        with open(WATERMARK_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return data.get("last_publish_year")

    except FileNotFoundError:
        return None

    except (json.JSONDecodeError, OSError) as error:
        print(f"Unable to read watermark: {error}")
        return None


# --------------------------------------------------
# Incremental Load
# --------------------------------------------------

def fetch_incremental_books(subject, watermark):
    """
    Fetch books newer than the previous watermark.

    Only books with first_publish_year greater
    than the stored watermark are returned.
    """

    if watermark is None:
        print("No valid watermark available.")
        return []

    all_books = fetch_all_books(subject)

    incremental_books = [
        book
        for book in all_books
        if isinstance(book.get("first_publish_year"), int)
        and not isinstance(book.get("first_publish_year"), bool)
        and book["first_publish_year"] > watermark
    ]

    return incremental_books


# --------------------------------------------------
# Main Execution
# --------------------------------------------------

def main():

    print("=" * 60)
    print("BOOKNEST - DATA INGESTION PIPELINE")
    print("=" * 60)

    previous_watermark = load_watermark()

    # First execution: Perform a full load
    if previous_watermark is None:

        print("\nFIRST RUN - FULL LOAD")
        print("-" * 60)

        all_books = fetch_all_books(SUBJECT)

        print(f"\nTotal books retrieved: {len(all_books)}")

        watermark = calculate_watermark(all_books)

        if watermark is None:
            print("No valid publication years found.")
            return

        print(f"Newest publication year: {watermark}")

        save_watermark(watermark)

        # Demonstrate what the next incremental run would retrieve
        print("\nINCREMENTAL LOAD DEMONSTRATION")
        print("-" * 60)

        new_books = fetch_incremental_books(SUBJECT, watermark)

    else:

        # Subsequent executions: Perform incremental load
        print("\nSUBSEQUENT RUN - INCREMENTAL LOAD")
        print("-" * 60)

        print(f"Previous watermark: {previous_watermark}")

        new_books = fetch_incremental_books(
            SUBJECT,
            previous_watermark
        )

    # Display incremental results
    print(f"\nNew books retrieved: {len(new_books)}")

    for index, book in enumerate(new_books, start=1):

        print(f"\nBook {index}")
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print(f"Publish Year: {book['first_publish_year']}")
        print(f"Rating: {book['rating']}")

    # Update watermark only when newer records are found
    if new_books:

        new_watermark = calculate_watermark(new_books)

        if new_watermark is not None:
            current_watermark = load_watermark()

            if current_watermark is None or new_watermark > current_watermark:
                save_watermark(new_watermark)

    print("\n" + "=" * 60)
    print("INGESTION COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
