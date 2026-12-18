\# StayNest – Azure Data Factory \& Data Orchestration



\## 1. Project Overview



This project implements an automated file movement solution using \*\*Azure Data Factory (ADF)\*\* and \*\*Azure Data Lake Storage Gen2 (ADLS Gen2)\*\*.



The objective is to automate the movement of CSV files from a source (`raw`) folder to a destination (`bronze`) folder. The solution uses Linked Services, Datasets, Copy Data, Get Metadata, and ForEach activities.



Additionally, a metadata-driven pipeline was implemented to dynamically identify and process multiple files without hardcoding individual filenames.



\## 2. Technology Stack



\- Azure Data Factory

\- Azure Data Lake Storage Gen2

\- Azure Blob Storage / ADLS Gen2 connectors

\- GitHub

\- CSV (Delimited Text)



\## 3. Azure Storage Structure



The following folder structure was created in the ADLS Gen2 storage account:



```text

staynest/

│

├── raw/

│   ├── hotels.csv

│   ├── customers.csv

│   └── bookings.csv

│

└── bronze/

&#x20;   ├── hotels.csv

&#x20;   ├── customers.csv

&#x20;   └── bookings.csv

```



\### Input Files



| File | Records | Description |

|---|---:|---|

| hotels.csv | 40 | Hotel information |

| customers.csv | 200 | Customer information |

| bookings.csv | 800 | Booking information |



\## 4. Linked Service Configuration



Created a reusable Linked Service to establish connectivity between Azure Data Factory and ADLS Gen2.



| Property | Configuration |

|---|---|

| Linked Service Name | `cb\_adlslinkedservice16` |

| Storage Type | Azure Data Lake Storage Gen2 |

| Connection Test | Successful |



The Linked Service is reused across all datasets, avoiding the need to configure separate connections.



\## 5. Dataset Configuration



Three datasets were created for the assignment.



| Dataset | Purpose | Container | Folder |

|---|---|---|---|

| `ds\_source` | Read source CSV files | staynest | raw |

| `ds\_sink` | Write destination CSV files | staynest | bronze |

| `ds\_raw\_folder` | Read folder metadata | staynest | raw |



All datasets use the DelimitedText format with the first row configured as the header.



\### Dataset Parameterization



For the metadata-driven pipeline, the source and sink datasets were parameterized to accept dynamic filenames.



\*\*Parameter:\*\*



| Name | Type |

|---|---|

| fileName | String |



\*\*Source dataset – File name expression:\*\*



```text

@dataset().fileName

```



\*\*Sink dataset – File name expression:\*\*



```text

@dataset().fileName

```



This allows the pipeline to process different filenames using the same reusable datasets.



\## 6. Pipeline Implementation



\### Q1 – Create Linked Service



Created a Linked Service named `cb\_adlslinkedservice16` to connect Azure Data Factory with ADLS Gen2.



The connection was tested successfully to ensure that ADF could access the storage account.



\### Q2 – Create Datasets



Created two DelimitedText datasets:



\- `ds\_source` points to `staynest/raw/hotels.csv`.

\- `ds\_sink` points to the `staynest/bronze` folder.



Both datasets use the same Linked Service and have the first-row-as-header option enabled.



\### Q3 – Copy Data Activity



Created a pipeline named:



`pl\_copy\_raw\_to\_bronze`



Configured a Copy Data activity with:



\- Source dataset: `ds\_source`

\- Sink dataset: `ds\_sink`



The pipeline was executed using Debug to copy `hotels.csv` from the raw folder to the bronze folder.



\*\*Execution Results:\*\*



| Metric | Result |

|---|---:|

| Execution Status | Succeeded |

| Files Read | 1 |

| Files Written | 1 |

| Rows Read | 40 |

| Rows Copied | 40 |

| Errors | 0 |

| Copy Duration | 10 seconds |



The destination file was successfully created as `hotels.csv`.



\### Q4 – Get Metadata Activity



Created an additional dataset named `ds\_raw\_folder`, pointing to the raw folder without specifying a filename.



Added a Get Metadata activity named `Get\_Metadata\_Raw` and configured its Field List with `Child Items`.



The activity successfully returned the following files:



\- bookings.csv

\- customers.csv

\- hotels.csv



This confirmed that ADF could dynamically retrieve the filenames available in the source folder.



\## 7. Optional Stretch Goal – Metadata-Driven Pipeline



Implemented an additional pipeline to automate the movement of all files from the raw folder to the bronze folder.



\*\*Pipeline Name:\*\*



`pl\_metadata\_driven\_file\_copy`



\### Pipeline Architecture



```text

Get Metadata

&#x20;    |

&#x20;    | Child Items

&#x20;    v

ForEach

&#x20;    |

&#x20;    | Iterate through filenames

&#x20;    v

Copy Data

&#x20;    |

&#x20;    v

Bronze Folder

```



\### Step 1 – Get Metadata



Configured the Get Metadata activity to retrieve all child items from the raw folder.



Dataset: `ds\_raw\_folder`



Field List: `Child Items`



\### Step 2 – ForEach Activity



Added a ForEach activity named `ForEach\_Files`.



Configured the Items property using:



```text

@activity('Get\_Metadata\_Raw').output.childItems

```



Enabled Sequential execution to process files one by one.



\### Step 3 – Copy Data Activity



Added a Copy Data activity named `Copy\_File` inside the ForEach activity.



\*\*Source Configuration:\*\*



\- Dataset: `ds\_source`

\- Parameter: `fileName`



Dynamic filename expression:



```text

@item().name

```



\*\*Sink Configuration:\*\*



\- Dataset: `ds\_sink`

\- Parameter: `fileName`



Dynamic filename expression:



```text

@item().name

```



The same filename is passed to both source and sink datasets, ensuring that the original filenames are retained during file movement.



\### Step 4 – Execution and Validation



Executed the metadata-driven pipeline using Debug.



The pipeline successfully identified and copied all three files from raw to bronze.



| File | Source | Destination | Status |

|---|---|---|---|

| hotels.csv | raw | bronze | Success |

| customers.csv | raw | bronze | Success |

| bookings.csv | raw | bronze | Success |



All three files were verified in the bronze folder.



\## 8. Key Learning Outcomes



Through this assignment, the following Azure Data Factory concepts were implemented:



1\. \*\*Linked Services:\*\* Establishing reusable connections between ADF and Azure Storage.

2\. \*\*Datasets:\*\* Defining source and destination data locations.

3\. \*\*Copy Data Activity:\*\* Moving files between storage folders.

4\. \*\*Get Metadata Activity:\*\* Retrieving file information and folder contents.

5\. \*\*ForEach Activity:\*\* Iterating through multiple files sequentially.

6\. \*\*Dataset Parameters:\*\* Building reusable datasets using dynamic filenames.

7\. \*\*Dynamic Content:\*\* Using `@item().name` and activity output expressions.

8\. \*\*Git Integration:\*\* Maintaining ADF resources as JSON definitions in GitHub.



\## 9. GitHub Repository



All Azure Data Factory resources are maintained in the following GitHub repository:



\*\*Repository:\*\* \[Code\_Basics](https://github.com/Syed-Ibrahim-96/Code\_Basics)



\*\*Branch:\*\* `main`



\*\*Project Folder:\*\* `Week-5/S11 - Enterprise Data Pipelines`



ADF Git integration was configured using the following settings:



| Property | Value |

|---|---|

| Repository | Code\_Basics |

| Collaboration Branch | main |

| Publish Branch | adf\_publish |

| Root Folder | /Week-5/S11 - Enterprise Data Pipelines |



Changes were saved to GitHub using Save All, and the ADF resources were deployed using Publish.



\## 10. Conclusion



Successfully implemented an Azure Data Factory-based file movement solution using ADLS Gen2.



The basic pipeline demonstrates file movement using Copy Data, while the metadata-driven pipeline dynamically discovers and processes multiple files using Get Metadata and ForEach.



The metadata-driven approach eliminates hardcoded filenames and makes the pipeline reusable. New files added to the source folder can be processed without modifying the pipeline, provided they follow the configured dataset format.



\---



\*\*Project:\*\* StayNest – Azure Data Factory and Data Orchestration  

\*\*Session:\*\* 9  

\*\*Platform:\*\* Azure Data Factory  

\*\*Storage:\*\* Azure Data Lake Storage Gen2

