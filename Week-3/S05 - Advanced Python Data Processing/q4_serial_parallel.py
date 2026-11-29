
"""
Q4 - Serial vs Parallel Processing
Booknest - Advanced Python Data Processing

Part 1: Execute genre scoring serially.
Part 2: Execute genre scoring using ProcessPoolExecutor.
Part 3: Compare execution times and validate results.
"""

import math
import os
import time

from concurrent.futures import ProcessPoolExecutor


# --------------------------------------------------
# Configuration
# --------------------------------------------------

GENRES = [
    "Biography",
    "Children",
    "Fiction",
    "History",
    "Mystery",
    "Romance",
    "Sci-Fi",
    "Self-Help"
]

# Number of iterations per genre.
# Increase this if the parallel workload finishes too quickly.
ITERATIONS = 3_000_000


# --------------------------------------------------
# CPU-intensive scoring function
# --------------------------------------------------

def score_genre(genre):
    """
    Perform a CPU-intensive scoring calculation for a genre.

    Each genre receives a deterministic score based on
    repeated mathematical calculations.

    This function is defined at the top level so that
    multiprocessing can serialize it and send it to workers.
    """

    seed = sum(ord(character) for character in genre)

    total_score = 0.0

    for i in range(1, ITERATIONS + 1):

        value = ((i * seed) % 1000) + 1

        total_score += math.sqrt(value)

    return {
        "genre": genre,
        "score": round(total_score, 4)
    }


# --------------------------------------------------
# Part 1: Serial Processing
# --------------------------------------------------

def run_serial(genres):
    """
    Execute genre scoring one at a time.
    """

    results = []

    for genre in genres:

        result = score_genre(genre)

        results.append(result)

    return results


# --------------------------------------------------
# Part 2: Parallel Processing
# --------------------------------------------------

def run_parallel(genres, workers):
    """
    Execute genre scoring across multiple processes.

    ProcessPoolExecutor creates worker processes.

    pool.map() distributes the genre-scoring jobs
    across the available workers.
    """

    with ProcessPoolExecutor(max_workers=workers) as pool:

        results = list(pool.map(score_genre, genres))

    return results


# --------------------------------------------------
# Part 3: Main Execution
# --------------------------------------------------

def main():

    print("=" * 65)
    print("BOOKNEST - SERIAL VS PARALLEL PROCESSING")
    print("=" * 65)

    # Detect available CPU cores
    core_count = os.cpu_count() or 1

    # Avoid creating more workers than available jobs or cores
    worker_count = min(len(GENRES), core_count)

    print(f"\nCPU cores available: {core_count}")
    print(f"Genres to process: {len(GENRES)}")
    print(f"Parallel workers: {worker_count}")
    print(f"Iterations per genre: {ITERATIONS:,}")

    # ----------------------------------------------
    # Serial Execution
    # ----------------------------------------------

    print("\nPART 1: SERIAL PROCESSING")
    print("-" * 65)

    serial_start = time.perf_counter()

    serial_results = run_serial(GENRES)

    serial_end = time.perf_counter()

    serial_time = serial_end - serial_start

    print("\nSerial Results:")

    for result in serial_results:

        print(
            f"{result['genre']:<15} "
            f"Score: {result['score']:,.4f}"
        )

    print(f"\nSerial execution time: {serial_time:.2f} seconds")

    # ----------------------------------------------
    # Parallel Execution
    # ----------------------------------------------

    print("\nPART 2: PARALLEL PROCESSING")
    print("-" * 65)

    parallel_start = time.perf_counter()

    parallel_results = run_parallel(
        GENRES,
        worker_count
    )

    parallel_end = time.perf_counter()

    parallel_time = parallel_end - parallel_start

    print("\nParallel Results:")

    for result in parallel_results:

        print(
            f"{result['genre']:<15} "
            f"Score: {result['score']:,.4f}"
        )

    print(f"\nParallel execution time: {parallel_time:.2f} seconds")

    # ----------------------------------------------
    # Compare Results
    # ----------------------------------------------

    print("\nPART 3: PERFORMANCE COMPARISON")
    print("-" * 65)

    results_match = serial_results == parallel_results

    print(f"Results match: {results_match}")

    print(f"Serial execution time:   {serial_time:.2f} seconds")
    print(f"Parallel execution time: {parallel_time:.2f} seconds")

    if parallel_time > 0:

        speedup = serial_time / parallel_time

        print(f"Speedup: {speedup:.2f}x")

    if parallel_time < serial_time:

        print("\nParallel processing was faster.")

    elif parallel_time > serial_time:

        print("\nSerial processing was faster in this run.")

    else:

        print("\nBoth approaches took approximately the same time.")

    # ----------------------------------------------
    # Final Validation
    # ----------------------------------------------

    print("\nFINAL VALIDATION")
    print("-" * 65)

    print(f"CPU cores detected: {core_count}")
    print(f"Worker processes used: {worker_count}")
    print(f"Number of genres processed: {len(GENRES)}")
    print(f"Results identical: {results_match}")

    print("\n" + "=" * 65)
    print("PROCESSING COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
