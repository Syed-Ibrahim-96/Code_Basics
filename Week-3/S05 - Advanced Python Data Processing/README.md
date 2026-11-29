# Booknest -- Advanced Python Data Processing

A hands-on Python project for the Codebasics Data Engineering Bootcamp,
Session 5. The assignment uses a small online-bookstore scenario to
practise API ingestion, pagination and incremental loading, asynchronous
I/O, CPU parallelism, chunked file processing, memory optimization, and
unit testing.

## Project objectives

  -------------------------------------------------------------------------------------
  Question                Topic                   What the script demonstrates
  ----------------------- ----------------------- -------------------------------------
  Q1                      API integration         Calls the Open Library Search API,
                                                  normalizes book fields, applies a
                                                  request timeout and handles errors
                                                  with a local fallback.

  Q2                      Pagination and          Pages through API results with a page
                          incremental ingestion   cap, records the newest publication
                                                  year as a watermark, and filters for
                                                  books newer than that watermark.

  Q3                      Synchronous vs          Fetches result counts for multiple
                          asynchronous            subjects sequentially and
                                                  concurrently using `asyncio.gather()`
                                                  and `asyncio.to_thread()`, then
                                                  compares timings and results.

  Q4                      Serial vs parallel      Runs a CPU-heavy genre-scoring
                          processing              function serially and with
                                                  `ProcessPoolExecutor`/`pool.map()`,
                                                  then compares execution time and
                                                  results.

  Q5                      Streaming and memory    Reads `sales.csv` in chunks,
                          optimization            aggregates revenue by genre, converts
                                                  selected columns to `float32` and
                                                  `category`, and compares memory
                                                  usage.

  Q6                      Testing with pytest     Tests the four pricing functions,
                                                  including zero/full discounts and
                                                  delivery-fee threshold boundaries.
  -------------------------------------------------------------------------------------

## Project structure

The following reflects the working layout used for this solution. Keep
the test file beside `pricing.py`.

``` text
Booknest/
├── .venv/
├── q1_api_integration.py
├── q2_ingestion_incremental.py
├── q3_sync_async.py
├── q4_serial_parallel.py
├── q5_streaming_memory.py
├── sales.csv
├── offline_books.json
├── watermark.json                 # created by Q2 after running it
└── starter/
    ├── pricing.py
    └── test_pricing.py
```

If your starter data files are still inside the original `data/` or
`starter/` directories, keep the paths in the scripts consistent with
their actual locations. In this working copy, `sales.csv` and
`offline_books.json` are expected in the `Booknest/` project root.

## Requirements

-   Python (the solution was run with Python 3.14.6).
-   `requests`
-   `pandas`
-   `pytest`
-   Internet access for the live Open Library API tasks (Q1--Q3). Q4--Q6
    run locally without API access.

## Setup on Windows (PowerShell)

Open a terminal in the `Booknest` project directory.

``` powershell
# Create the virtual environment (only if it does not already exist)
python -m venv .venv

# Activate it
.\.venv\Scripts\Activate.ps1

# Install project dependencies
python -m pip install requests pandas pytest

# Confirm the libraries are available
python -c "import requests, pandas, pytest; print('ready')"
```

If PowerShell blocks activation, use the virtual environment's Python
directly:

``` powershell
& ".\.venv\Scripts\python.exe" -m pip install requests pandas pytest
```

## Run the assignment scripts

Run these commands from the `Booknest/` project root with the virtual
environment active.

``` powershell
python q1_api_integration.py
python q2_ingestion_incremental.py
python q3_sync_async.py
python q4_serial_parallel.py
python q5_streaming_memory.py
```

### Q1 -- API integration

`q1_api_integration.py` calls the Open Library Search API and returns
normalized book records containing title, author, first publication
year, and rating. The request uses a timeout and exception handling. A
local sample is used when the API is unavailable.

### Q2 -- Pagination and incremental ingestion

`q2_ingestion_incremental.py` imports the Q1 API function, fetches pages
up to a configured cap, counts the full-load results, and stores the
newest publication year in `watermark.json`. The incremental step keeps
records whose publication year is greater than the saved watermark.

**Important limitation:** Open Library search results are
relevance-ranked, not guaranteed to be ordered by publication year. A
page cap and a publication-year watermark therefore demonstrate the
assignment's incremental pattern, but do not guarantee discovery of
every newly added or newly published record in a production pipeline.

### Q3 -- Synchronous vs asynchronous calls

`q3_sync_async.py` fetches result counts for several book subjects first
sequentially and then concurrently. It uses `asyncio.to_thread()` to run
the blocking HTTP requests without blocking the event loop,
`asyncio.gather()` to await the calls together, and
`time.perf_counter()` to compare elapsed time.

### Q4 -- Serial vs parallel CPU work

`q4_serial_parallel.py` runs the same genre-scoring workload in a serial
loop and with `ProcessPoolExecutor`. The worker function is defined at
module level, and process-pool execution is protected by
`if __name__ == "__main__":` for Windows compatibility.

### Q5 -- Chunked sales processing and memory optimization

`q5_streaming_memory.py` reads `sales.csv` using
`pandas.read_csv(..., chunksize=...)`, calculates revenue, and
accumulates totals by genre without loading the entire CSV into memory.
It then compares one chunk's memory usage before and after converting
`price` and `rating` to `float32`, and `genre`, `city`, and
`payment_type` to `category`.

### Q6 -- Unit tests

The `pricing.py` module is tested by `test_pricing.py`. Run pytest from
inside the `starter/` directory so that the test module can import
`pricing.py` directly.

``` powershell
cd starter
python -m pytest -v
```

Return to the project root when needed:

``` powershell
cd ..
```

## Results from the completed run

The following are the results observed during this assignment run. API
counts and timings can change between runs because the API data and
network conditions can change.

  -----------------------------------------------------------------------
  Question                            Observed result
  ----------------------------------- -----------------------------------
  Q1                                  Open Library API returned 10 book
                                      records in the tested request; the
                                      script displayed sample records.

  Q2                                  Full load fetched 50 records across
                                      5 pages; newest publication year
                                      observed was 2022; the subsequent
                                      incremental run returned 0 records
                                      newer than the watermark.

  Q3                                  Both approaches returned matching
                                      counts for all five subjects.
                                      Sequential time: 10.98 seconds;
                                      asynchronous time: 1.67 seconds;
                                      observed speed-up: 6.57×.

  Q4                                  8 logical/available CPU cores were
                                      reported by the run; serial time:
                                      6.46 seconds; parallel time: 2.64
                                      seconds; observed speed-up: 2.45×;
                                      results matched.

  Q5                                  Processed 300,000 rows in 6 chunks
                                      of 50,000. Total revenue:
                                      ₹720,660,597.19. Memory for the
                                      sampled chunk decreased from
                                      15,377.29 KB to 7,018.81 KB (54.36%
                                      reduction).

  Q6                                  16 pytest tests passed in 0.11
                                      seconds.
  -----------------------------------------------------------------------

### Q5 revenue by genre (observed run)

  Genre               Revenue (INR)
  ----------- ---------------------
  Biography          ₹90,250,648.46
  Children           ₹89,690,096.86
  Fiction            ₹90,348,684.30
  History            ₹90,321,844.77
  Mystery            ₹89,818,082.31
  Romance            ₹90,431,882.32
  Sci-Fi             ₹89,920,073.20
  Self-Help          ₹89,879,284.97
  **Total**     **₹720,660,597.19**

## Key concepts demonstrated

-   **API resilience:** HTTP timeout, exception handling, and local
    fallback data.
-   **Pagination:** Iterating through API pages with a maximum page
    limit.
-   **Watermarking:** Using the newest observed publication year to
    illustrate incremental filtering.
-   **Concurrency for I/O:** `asyncio`, `asyncio.gather()`, and
    `asyncio.to_thread()`.
-   **Multiprocessing for CPU work:** `ProcessPoolExecutor` and
    `pool.map()`.
-   **Streaming:** Processing large CSV files in bounded chunks.
-   **Memory optimization:** Choosing narrower numeric types and
    categorical types for repeated values.
-   **Automated testing:** Using pytest assertions to protect pricing
    calculations and edge cases.

## Submission checklist

-   [ ] Include all six question scripts in the repository.
-   [ ] Include `starter/pricing.py` and `starter/test_pricing.py`.
-   [ ] Include the required input data files, subject to the
    assignment's repository/data-sharing instructions.
-   [ ] Include this `README.md`.
-   [ ] Do not commit `.venv/`, `.pytest_cache/`, or Python
    `__pycache__/` folders.
-   [ ] Run the scripts and pytest from a clean checkout after
    confirming the documented file paths.
-   [ ] Push the project to a **public GitHub repository** and submit
    the repository link, as required by the assignment brief.

## Notes

This repository is an educational assignment, not a production-ready
ingestion service. In particular, a publication-year watermark is a
simplified demonstration; a production incremental API pipeline should
use a source-supported update timestamp or another reliable
change-tracking mechanism, plus durable state and duplicate handling.
