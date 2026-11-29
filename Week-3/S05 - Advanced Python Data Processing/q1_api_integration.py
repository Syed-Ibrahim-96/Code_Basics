
"""
Q1 - API Integration
Booknest - Advanced Python Data Processing

Fetch books from Open Library API.
If the API is unavailable, use offline_books.json.
"""

import json
from pathlib import Path

import requests


# --------------------------------------------------
# Configuration
# --------------------------------------------------

BASE_URL = "https://openlibrary.org/search.json"

LIMIT = 10
TIMEOUT = 15

OFFLINE_FILE = Path(__file__).with_name("offline_books.json")


# --------------------------------------------------
# Offline fallback
# --------------------------------------------------

def get_offline_books(page):
    """
    Read books from the local JSON file when
    the Open Library API is unavailable.
    """

    try:
        with open(OFFLINE_FILE, "r", encoding="utf-8") as file:
            books = json.load(file)

        start = (page - 1) * LIMIT
        end = start + LIMIT

        selected_books = books[start:end]

        return [
            {
                "title": book.get("title"),
                "author": ", ".join(book.get("author_name") or []),
                "first_publish_year": book.get("first_publish_year"),
                "rating": book.get("ratings_average")
            }
            for book in selected_books
        ]

    except (FileNotFoundError, json.JSONDecodeError, OSError) as error:
        print(f"Unable to read offline data: {error}")
        return []


# --------------------------------------------------
# API Integration
# --------------------------------------------------

def get_books(subject, page):
    """
    Fetch books from Open Library Search API.

    Parameters:
        subject: Book subject or search keyword.
        page: Page number to retrieve.

    Returns:
        List of dictionaries containing book details.
    """

    if not isinstance(page, int) or isinstance(page, bool) or page < 1:
        raise ValueError("Page must be a positive integer.")

    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("Subject must be a non-empty string.")

    params = {
        "q": subject,
        "page": page,
        "limit": LIMIT,
        "fields": (
            "title,author_name,first_publish_year,"
            "ratings_average,edition_count"
        )
    }

    try:
        print(f"Fetching books for subject: {subject}, page: {page}")

        response = requests.get(
            BASE_URL,
            params=params,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        if not isinstance(data, dict):
            raise ValueError("Unexpected API response format.")

        docs = data.get("docs", [])

        if not isinstance(docs, list):
            raise ValueError("Invalid books data returned by API.")

        books = []

        for book in docs:
            authors = book.get("author_name") or []

            books.append({
                "title": book.get("title"),
                "author": ", ".join(authors),
                "first_publish_year": book.get("first_publish_year"),
                "rating": book.get("ratings_average")
            })

        return books

    except (requests.exceptions.RequestException, ValueError) as error:

        print(f"API request failed: {error}")
        print("Switching to offline sample data...")

        return get_offline_books(page)


# --------------------------------------------------
# Main Execution
# --------------------------------------------------

if __name__ == "__main__":

    subject = "python"
    page = 1

    books = get_books(subject, page)

    print("\nBooknest - Retrieved Books")
    print("=" * 60)

    if books:

        for index, book in enumerate(books[:5], start=1):

            print(f"\nBook {index}")
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(f"First Publish Year: {book['first_publish_year']}")
            print(f"Rating: {book['rating']}")

    else:
        print("No books available.")

    print("\n" + "=" * 60)
    print(f"Total books retrieved: {len(books)}")
