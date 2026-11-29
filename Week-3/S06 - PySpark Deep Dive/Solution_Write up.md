# StayNest -- Stakeholder Solution Write-ups

This document summarizes the approach and solution implemented for each
of the eight StayNest PySpark assignment questions. Each write-up is
limited to a maximum of three lines for stakeholder communication.

## Q1 -- Read and Inspect

Loaded the bookings, hotels, and customers CSV files into PySpark
DataFrames and inspected the bookings schema and sample records.\
Validated the dataset size at 12,000 bookings and generated descriptive
statistics for the numeric columns to understand data distribution and
completeness.

## Q2 -- Select and Filter

Selected the relevant booking attributes and filtered for completed
bookings with an amount greater than ₹10,000 in Goa or Mumbai.\
Applied combined PySpark column conditions using `col()`, `&`, and
`isin()`, returning 2,469 matching bookings.

## Q3 -- Derived Columns

Enhanced the bookings DataFrame with a GST-inclusive amount, a booking
value tier, and the month extracted from the booking date.\
Derived Budget, Standard, and Premium thresholds from the 33rd and 67th
percentiles of the actual booking amount distribution, while retaining
all 12,000 records.

## Q4 -- Aggregations

Aggregated completed bookings by city to calculate booking count, total
revenue, average booking amount, highest booking amount, and distinct
customer count.\
Sorted cities by revenue in descending order; the analysis covered 9,660
completed bookings across 10 cities, generating approximately ₹18.74
crore in revenue.

## Q5 -- Joins

Enriched booking records with hotel and customer details using inner,
left, and three-way joins.\
Used a left anti join to identify unmatched hotel references and
validated that there were zero orphaned bookings; the joins returned
12,000 records.

## Q6 -- Spark SQL and Window Functions

Used Spark SQL to calculate completed-booking revenue by hotel category
after joining bookings with hotel details.\
Applied `row_number()` over a window partitioned by city and ordered by
hotel revenue descending to identify the top three hotels in each of the
10 cities.

## Q7 -- Write Results

Persisted the city-level revenue aggregation in Parquet format and as a
managed Delta table using `saveAsTable()`.\
Read the Delta table back and validated that all 10 city records and the
expected six-column schema were available.

## Q8 -- Chained Pipeline

Built a single chained PySpark pipeline to filter completed bookings,
join hotel details, and retain hotels with a star rating of at least
4.0.\
Grouped the qualifying bookings by city, summed revenue, sorted the
results in descending order, and returned the top five cities in one
final `.show()` action.
