\# StayNest – Session 7: Delta Lake \& Lakehouse Engineering

\## Stakeholder Solution Write-up



\### Q1 – Read the Query Plan and Force a Broadcast Join



\*\*Write-up:\*\*



Analyzed the execution plans for normal and broadcast joins between bookings and hotels. Databricks automatically selected Broadcast Hash Join because the hotels dataset is relatively small, and explicitly forcing broadcast produced the same execution strategy, avoiding shuffle of the larger bookings dataset.



\### Q2 – Create a Delta Table and Read Its History



\*\*Write-up:\*\*



Created a managed Delta table from the bookings dataset and performed UPDATE and DELETE operations to modify booking records. Used DESCRIBE HISTORY to examine the transaction log and validate the separate versioned commits.



\### Q3 – Time Travel and RESTORE



\*\*Write-up:\*\*



Used Delta Lake Time Travel to retrieve the table's original state at version 0 and compare it with the modified version. Executed RESTORE to revert the table to version 0, recovering all 12,000 original records while retaining transaction history.



\### Q4 – OPTIMIZE and ZORDER



\*\*Write-up:\*\*



Used OPTIMIZE to compact smaller data files and ZORDER BY (city) to colocate records based on city values. This helps improve data skipping and query performance for city-based filters, while status is less suitable due to its low cardinality.



\### Q5 – Bronze Layer: Land the Raw Data



\*\*Write-up:\*\*



Created the Bronze layer by ingesting all 12,000 raw booking records into a managed Delta table without filtering or modifying the source data. Added an ingested\_at timestamp to capture the data ingestion time for auditing and traceability.



\### Q6 – Silver Layer: Clean and Conform



\*\*Write-up:\*\*



Built the Silver layer by filtering completed bookings from Bronze and enriching them with hotel attributes through a join on hotel\_id. Retained relevant booking details along with hotel name, category, and star rating, producing 9,660 records.



\### Q7 – Gold Layer: Business-Ready Aggregation



\*\*Write-up:\*\*



Created the Gold layer by aggregating completed bookings from Silver at the city level. Calculated the total number of bookings and revenue for each city, then sorted the results by revenue in descending order to support business reporting.



\### Q8 – Incremental Load Using MERGE



\*\*Write-up:\*\*



Implemented a Delta MERGE operation using booking\_id as the matching key to process the daily updates batch. Updated 150 existing bookings and inserted 50 new bookings in a single operation, increasing the target table count from 12,000 to 12,050.

