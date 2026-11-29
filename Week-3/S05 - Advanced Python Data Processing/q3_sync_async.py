
"""
Q3 - Synchronous vs Asynchronous Processing
Booknest - Advanced Python Data Processing

Part 1: Fetch book counts synchronously.
Part 2: Fetch book counts asynchronously.
Part 3: Compare execution times and results.
"""

import asyncio
import json
import time
from pathlib import Path

import requests


# --------------------------------------------------
# Configuration
# --------------------------------------------------

BASE_URL = "https://openlibrary.org/search.json"

TIMEOUT = 15

SUBJECTS = [
    "python",
    "data science",
    "machine learning",
    "programming",
    "databases"
]

OFFLINE_FILE = Path(__file__).with_name("offline_books.json")


# --------------------------------------------------
# Offline Fallback
# --------------------------------------------------

def get_offline_count():
    """
    Return the number of books in the offline sample
    if the API is unavailable.

    Note: This is the sample size, not the actual
    subject-specific Open Library result count.
    """

    try:
        with open(OFFLINE_FILE, "r", encoding="utf-8") as file:
            books = json.load(file)

        return len(books)

    except (FileNotFoundError, json.JSONDecodeError, OSError) as error:
        print(f"Unable to read offline data: {error}")
        return 0


# --------------------------------------------------
# Common API Function
# --------------------------------------------------

def fetch_book_count(subject):
    """
    Fetch the total number of books for a subject.

    Uses requests.get() to retrieve numFound.

    Falls back to the offline sample if the API fails.
    """

    params = {
        "q": subject,
        "page": 1,
        "limit": 1,
        "fields": "title"
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=TIMEOUT
        )

        response.raise_for_status()

        data = response.json()

        if not isinstance(data, dict):
            raise ValueError("Unexpected API response format.")

        count = data.get("numFound")

        if not isinstance(count, int):
            raise ValueError("API response does not contain a valid numFound.")

        return count

    except (requests.exceptions.RequestException, ValueError) as error:

        print(
            f"API request failed for '{subject}': {error}. "
            "Using offline sample count."
        )

        return get_offline_count()


# --------------------------------------------------
# Part 1: Synchronous Execution
# --------------------------------------------------

def fetch_counts_sync(subjects):
    """
    Fetch book counts one subject at a time.
    """

    results = {}

    for subject in subjects:

        print(f"Fetching synchronously: {subject}")

        count = fetch_book_count(subject)

        results[subject] = count

    return results


# --------------------------------------------------
# Part 2: Asynchronous Execution
# --------------------------------------------------

async def fetch_counts_async(subjects):
    """
    Fetch book counts concurrently.

    asyncio.to_thread() runs the blocking requests
    calls in separate worker threads.

    asyncio.gather() waits for all tasks to finish.
    """

    tasks = [
        asyncio.to_thread(fetch_book_count, subject)
        for subject in subjects
    ]

    counts = await asyncio.gather(*tasks)

    results = dict(zip(subjects, counts))

    return results


# --------------------------------------------------
# Main Execution
# --------------------------------------------------

def main():

    print("=" * 65)
    print("BOOKNEST - SYNCHRONOUS VS ASYNCHRONOUS PROCESSING")
    print("=" * 65)

    # ----------------------------------------------
    # Synchronous execution
    # ----------------------------------------------

    print("\nPART 1: SYNCHRONOUS EXECUTION")
    print("-" * 65)

    sync_start = time.perf_counter()

    sync_results = fetch_counts_sync(SUBJECTS)

    sync_end = time.perf_counter()

    sync_time = sync_end - sync_start

    print("\nSynchronous Results:")

    for subject, count in sync_results.items():
        print(f"{subject}: {count:,} books")

    print(f"\nSynchronous execution time: {sync_time:.2f} seconds")

    # ----------------------------------------------
    # Asynchronous execution
    # ----------------------------------------------

    print("\nPART 2: ASYNCHRONOUS EXECUTION")
    print("-" * 65)

    async_start = time.perf_counter()

    async_results = asyncio.run(fetch_counts_async(SUBJECTS))

    async_end = time.perf_counter()

    async_time = async_end - async_start

    print("\nAsynchronous Results:")

    for subject, count in async_results.items():
        print(f"{subject}: {count:,} books")

    print(f"\nAsynchronous execution time: {async_time:.2f} seconds")

    # ----------------------------------------------
    # Part 3: Compare Results
    # ----------------------------------------------

    print("\nPART 3: PERFORMANCE COMPARISON")
    print("-" * 65)

    results_match = sync_results == async_results

    print(f"Results match: {results_match}")

    print(f"Synchronous time:  {sync_time:.2f} seconds")
    print(f"Asynchronous time: {async_time:.2f} seconds")

    if async_time > 0:

        speedup = sync_time / async_time

        print(f"Speedup: {speedup:.2f}x")

    if async_time < sync_time:
        print("\nAsynchronous execution was faster.")

    elif async_time > sync_time:
        print("\nSynchronous execution was faster in this run.")

    else:
        print("\nBoth approaches took approximately the same time.")

    print("\n" + "=" * 65)
    print("PROCESSING COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
