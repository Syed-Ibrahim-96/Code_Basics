
## Solution Summary

The following concise summaries explain the approach and outcome for
each assignment question.

### Q1 -- API Integration

Integrated the **Open Library Search API** using Python `requests` to
retrieve book details such as title, author, publication year, and
ratings. Implemented **timeout handling, exception handling, and offline
fallback** to ensure the script handles API failures gracefully.

### Q2 -- Pagination and Incremental Ingestion

Implemented **paginated data extraction** with a configurable page limit
and tracked the latest publication year using a **watermark**.
Subsequent runs use this watermark to identify books with publication
years newer than the last recorded value.

### Q3 -- Synchronous vs Asynchronous Processing

Compared sequential API calls with **asynchronous execution** using
`asyncio.gather()` and `asyncio.to_thread()`. Both approaches returned
identical results, while asynchronous execution reduced the observed
runtime from **10.98 seconds to 1.67 seconds (6.57× faster)**.

### Q4 -- Serial vs Parallel Processing

Implemented a CPU-intensive genre-scoring operation using both **serial
execution** and `ProcessPoolExecutor` with multiple worker processes.
Both approaches produced identical results, while parallel execution
improved the observed runtime from **6.46 seconds to 2.64 seconds (2.45×
faster)**.

### Q5 -- File Streaming and Memory Optimization

Processed the **300,000-row sales dataset in chunks of 50,000 records**
to calculate revenue by genre without loading the entire file into
memory. Optimized DataFrame memory using `float32` and `category` data
types, achieving a **54.36% reduction in memory usage**.

### Q6 -- Unit Testing with pytest

Developed **16 pytest test cases** to validate all four pricing
functions, covering normal scenarios and important edge cases such as
zero discount, full discount, and delivery-fee threshold boundaries. All
**16 tests passed successfully**, confirming the expected pricing
calculations.
