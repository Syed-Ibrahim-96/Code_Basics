# StayNest -- PySpark Deep Dive

A hands-on PySpark assignment completed as part of the Codebasics Data
Engineering Bootcamp (Session 6). The project uses hotel booking data to
practise reading, inspecting, transforming, aggregating, joining,
ranking, and writing data with the PySpark DataFrame API and Spark SQL
in Databricks.

## Project Overview

StayNest is a hotel booking platform. This assignment uses three
datasets---bookings, hotels, and customers---to answer business
questions such as revenue by city, revenue by hotel category, and the
top-performing hotels in each city.

**Platform:** Databricks Free Edition (Serverless)\
**Language:** Python / PySpark\
**Query engine:** Spark SQL\
**Storage formats:** Parquet and Delta

## Dataset

The assignment provides the following CSV files:

  ------------------------------------------------------------------------
  File                                          Rows Description
  --------------------- ---------------------------- ---------------------
  `bookings.csv`                              12,000 Hotel booking
                                                     transactions

  `hotels.csv`                                   200 Hotel details,
                                                     category, city, and
                                                     star rating

  `customers.csv`                              2,000 Customer details and
                                                     membership
                                                     information
  ------------------------------------------------------------------------

### Key columns

**Bookings** - `booking_id`: Unique booking identifier - `customer_id`:
Customer reference - `hotel_id`: Hotel reference - `booking_date`: Date
the booking was made - `city`: Hotel city - `nights`: Number of nights -
`amount`: Booking value in INR - `status`: `completed`, `cancelled`, or
`pending`

**Hotels** - `hotel_id`: Unique hotel identifier - `hotel_name`: Hotel
name - `city`: Hotel city - `category`: `Budget`, `Premium`, or
`Luxury` - `star_rating`: Hotel star rating

**Customers** - `customer_id`: Unique customer identifier -
`customer_name`: Customer name - `city`: Customer home city -
`signup_date`: Customer signup date - `membership`: Membership level

For revenue calculations, the assignment uses `status = 'completed'`
unless a task specifies otherwise.

## Assignment Tasks and Implementation

  -----------------------------------------------------------------------------
  Task                    Topic                   Implementation
  ----------------------- ----------------------- -----------------------------
  1                       Read and inspect        Loaded and inspected the
                                                  bookings DataFrame: schema,
                                                  sample rows, record count,
                                                  and numeric summary
                                                  statistics

  2                       Select and filter       Selected relevant columns and
                                                  filtered completed bookings
                                                  above ₹10,000 in Goa or
                                                  Mumbai

  3                       Derived columns         Added GST-inclusive amount,
                                                  data-driven booking value
                                                  tiers, and booking month

  4                       Aggregations            Calculated city-wise booking
                                                  count, revenue, average
                                                  amount, largest booking, and
                                                  distinct customers

  5                       Joins                   Performed inner, left, and
                                                  left-anti joins, followed by
                                                  a three-way
                                                  bookings--hotels--customers
                                                  join

  6                       Spark SQL and windows   Calculated revenue by hotel
                                                  category using Spark SQL and
                                                  ranked the top three hotels
                                                  by revenue within each city
                                                  using `row_number()`

  7                       Write results           Wrote city revenue to Parquet
                                                  and a Delta table, then read
                                                  the Delta table back

  8                       Chained pipeline        Built one chained
                                                  transformation to find the
                                                  top five revenue-generating
                                                  cities among completed
                                                  bookings at hotels rated 4.0
                                                  or higher
  -----------------------------------------------------------------------------

## Notable Results

The following results were observed during execution:

-   Loaded **12,000 bookings**, **200 hotels**, and **2,000 customers**.
-   Question 2 returned **2,469** completed bookings above ₹10,000 in
    Goa or Mumbai:
    -   Goa: 1,396
    -   Mumbai: 1,073
-   Question 3 created three booking value tiers using the 33rd and 67th
    percentiles calculated from the booking amount distribution:
    -   Budget threshold: ₹8,359.15
    -   Standard threshold: ₹22,013.26
    -   Budget: 3,960 records; Standard: 4,081; Premium: 3,959
-   Question 4 aggregated **9,660 completed bookings** across **10
    cities**, with overall revenue of approximately **₹18.74 crore**.
-   Question 5 found **zero orphaned bookings** in the
    bookings-to-hotels check. The inner, left, and three-way joins each
    returned 12,000 records.
-   Question 6 ranked three hotels in each of the 10 cities, producing
    30 ranked records. Luxury hotels generated the highest category
    revenue.
-   Question 7 wrote and read back the 10-row city revenue result using
    Delta; the Parquet output was also written.
-   Question 8 returned the top five cities by revenue among completed
    bookings associated with hotels rated at least 4.0.

## Databricks Setup and Execution

1.  Create or open a Databricks Free Edition workspace.

2.  Create a Volume and upload `bookings.csv`, `hotels.csv`, and
    `customers.csv`.

3.  Import `StayNest_S06_assignment_notebook.py` into the Databricks
    workspace as a notebook.

4.  Set the `BASE` variable in the setup cell to the Volume path
    containing the CSV files. For this project, the path used was:

    ``` python
    BASE = "/Volumes/workspace/default/staynest"
    ```

5.  Attach the notebook to Serverless compute.

6.  Run the notebook cells in order, from Section 0 through Task 8.

7.  Keep the cell outputs visible before exporting the notebook.

The setup cell reads the CSV files with headers and inferred schemas and
creates `bookings_df`, `hotels_df`, and `customers_df`.

## Repository Structure

A suggested GitHub repository layout:

``` text
staynest-pyspark-assignment/
├── README.md
├── StayNest_S06_assignment_notebook.py
└── data/
    ├── bookings.csv
    ├── hotels.csv
    └── customers.csv
```

If the assignment data should not be published, do not include the CSV
files in the public repository. Instead, document how to obtain them and
upload them to a Databricks Volume.

## Concepts Practised

-   Reading CSV files into PySpark DataFrames
-   Schema inspection and summary statistics
-   Column selection and filtering
-   Derived columns with `withColumn`, `when`, and `otherwise`
-   Aggregations with `groupBy` and `agg`
-   Inner, left, and left-anti joins
-   Spark SQL temporary views and queries
-   Window specifications and `row_number()`
-   Writing and reading Parquet and Delta
-   Building a readable chained DataFrame pipeline
-   Understanding Spark transformations, actions, and lazy evaluation

## Notes

-   The notebook is designed to run on Databricks Free Edition using
    Serverless compute.
-   Update the `BASE` path to match the Volume in your own workspace.
-   The Delta table name and output locations may need adjustment if
    your workspace uses a different catalog or schema.
-   The assignment asks that the completed notebook be exported with
    outputs visible and submitted through a public GitHub repository
    with this README.
