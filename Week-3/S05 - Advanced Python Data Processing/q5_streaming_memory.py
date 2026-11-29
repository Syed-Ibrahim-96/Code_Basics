
"""
Q5 - File Streaming and Memory Optimization
Booknest - Advanced Python Data Processing

Part 1: Stream sales.csv in chunks.
Part 2: Calculate revenue by genre.
Part 3: Optimize DataFrame memory usage.
Part 4: Compare memory before and after optimization.
"""

from pathlib import Path

import pandas as pd


# --------------------------------------------------
# Configuration
# --------------------------------------------------

SALES_FILE = Path(__file__).with_name("sales.csv")

CHUNK_SIZE = 50_000

COLUMNS_TO_CATEGORIZE = [
    "genre",
    "city",
    "payment_type"
]

COLUMNS_TO_CONVERT = [
    "price",
    "rating"
]


# --------------------------------------------------
# Part 1: File Streaming and Revenue Aggregation
# --------------------------------------------------

def calculate_revenue_by_genre(file_path, chunk_size):
    """
    Read sales.csv in chunks and calculate total
    revenue by genre without loading the entire file.

    Revenue = price * quantity

    Returns:
        Dictionary containing total revenue by genre.
    """

    revenue_by_genre = {}

    total_records = 0
    total_chunks = 0

    print("\nPART 1: FILE STREAMING")
    print("-" * 65)

    for chunk_number, chunk in enumerate(
        pd.read_csv(file_path, chunksize=chunk_size),
        start=1
    ):

        total_chunks += 1
        total_records += len(chunk)

        print(
            f"Processing chunk {chunk_number}: "
            f"{len(chunk):,} records"
        )

        # Calculate revenue for each sale
        chunk["revenue"] = chunk["price"] * chunk["quantity"]

        # Aggregate revenue by genre within this chunk
        chunk_revenue = (
            chunk.groupby("genre")["revenue"]
            .sum()
        )

        # Add chunk totals to the running dictionary
        for genre, revenue in chunk_revenue.items():

            revenue_by_genre[genre] = (
                revenue_by_genre.get(genre, 0.0) + revenue
            )

    print("\nStreaming Summary")
    print("-" * 65)

    print(f"Total records processed: {total_records:,}")
    print(f"Total chunks processed: {total_chunks}")

    return revenue_by_genre


# --------------------------------------------------
# Part 2: Memory Optimization
# --------------------------------------------------

def optimize_memory(file_path, chunk_size):
    """
    Read one chunk and optimize its data types.

    Convert:
        price          -> float32
        rating         -> float32
        genre          -> category
        city           -> category
        payment_type   -> category

    Compare memory usage before and after optimization.
    """

    print("\nPART 2: MEMORY OPTIMIZATION")
    print("-" * 65)

    # Read only the first chunk
    chunk = pd.read_csv(
        file_path,
        chunksize=chunk_size
    )

    sample_df = next(chunk, None)

    if sample_df is None:
        print("The sales file is empty.")
        return

    # Measure memory before optimization
    memory_before = sample_df.memory_usage(
        deep=True
    ).sum()

    print("\nData types before optimization:")
    print(sample_df.dtypes)

    print(
        f"\nMemory before optimization: "
        f"{memory_before / 1024:.2f} KB"
    )

    # Create a separate optimized DataFrame
    optimized_df = sample_df.copy()

    # Convert float64 columns to float32
    for column in COLUMNS_TO_CONVERT:

        optimized_df[column] = optimized_df[column].astype(
            "float32"
        )

    # Convert repetitive text columns to category
    for column in COLUMNS_TO_CATEGORIZE:

        optimized_df[column] = optimized_df[column].astype(
            "category"
        )

    # Measure memory after optimization
    memory_after = optimized_df.memory_usage(
        deep=True
    ).sum()

    print("\nData types after optimization:")
    print(optimized_df.dtypes)

    print(
        f"\nMemory after optimization: "
        f"{memory_after / 1024:.2f} KB"
    )

    # Calculate memory savings
    memory_saved = memory_before - memory_after

    reduction_percentage = (
        memory_saved / memory_before
    ) * 100 if memory_before > 0 else 0

    print("\nMemory Optimization Summary")
    print("-" * 65)

    print(f"Memory before: {memory_before / 1024:.2f} KB")
    print(f"Memory after:  {memory_after / 1024:.2f} KB")

    print(f"Memory saved:  {memory_saved / 1024:.2f} KB")

    print(
        f"Memory reduction: {reduction_percentage:.2f}%"
    )


# --------------------------------------------------
# Part 3: Main Execution
# --------------------------------------------------

def main():

    print("=" * 65)
    print("BOOKNEST - FILE STREAMING AND MEMORY OPTIMIZATION")
    print("=" * 65)

    # Validate input file
    if not SALES_FILE.exists():

        print(f"Error: Sales file not found: {SALES_FILE}")
        return

    # ----------------------------------------------
    # Streaming and aggregation
    # ----------------------------------------------

    revenue_by_genre = calculate_revenue_by_genre(
        SALES_FILE,
        CHUNK_SIZE
    )

    print("\nREVENUE BY GENRE")
    print("-" * 65)

    for genre, revenue in sorted(revenue_by_genre.items()):

        print(f"{genre:<15} ₹{revenue:,.2f}")

    total_revenue = sum(revenue_by_genre.values())

    print("-" * 65)
    print(f"{'TOTAL REVENUE':<15} ₹{total_revenue:,.2f}")

    # ----------------------------------------------
    # Memory optimization
    # ----------------------------------------------

    optimize_memory(
        SALES_FILE,
        CHUNK_SIZE
    )

    print("\n" + "=" * 65)
    print("PROCESSING COMPLETED")
    print("=" * 65)


if __name__ == "__main__":
    main()
