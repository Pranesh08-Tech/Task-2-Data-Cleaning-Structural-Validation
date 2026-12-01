# VirtualWorks Internship – Task 2
## Data Cleaning & Structural Validation

### Dataset disclosure
This project uses a **synthetic practice dataset created for demonstration** because no official dataset was supplied by VirtualWorks. It must not be represented as company-provided data. If an official dataset is later supplied, rerun the cleaning workflow on that data.

### Objective
Convert inconsistent customer records into a reliable, structured dataset suitable for analysis.

### Tools
- Python
- Pandas
- CSV

### Cleaning workflow and results
| Check | Before | After |
|---|---:|---:|
| Rows | 20 | 19 |
| Columns | 9 | 9 |
| Exact duplicate rows | 1 | 0 |
| Missing age values | 3 | 0 |
| Missing monthly spend values | 2 | 0 |

### Steps performed
1. Inspected the dataset dimensions, missing values, and duplicate rows.
2. Removed exact duplicate records.
3. Trimmed extra whitespace and standardized customer names, cities, plans, statuses, and email addresses.
4. Converted age and monthly spend to numeric data types.
5. Parsed signup dates into a consistent date format.
6. Replaced missing age and monthly spend values with their respective column medians.
7. Validated unique customer IDs, email format, plausible age range, non-negative spend, valid dates, and allowed plan/status categories.

### Validation results
The sample dataset passed the checks implemented in `clean_data.py`:
- Customer IDs are present and unique.
- Email values contain an `@` symbol.
- Ages are between 18 and 100.
- Monthly spend is non-negative.
- Signup dates are valid.
- Plan values are Basic, Standard, or Premium.
- Status values are Active or Inactive.

### Files
- `raw_customer_data.csv` – original synthetic practice data
- `cleaned_customer_data.csv` – cleaned output
- `clean_data.py` – reproducible cleaning and validation script

### Conclusion
The workflow demonstrates a repeatable data-cleaning process that improves consistency and checks structural quality while retaining the available customer records. Median imputation is a demonstration choice; for a real business dataset, the imputation strategy should be justified by the data and business context.

### Before submitting
Confirm with your VirtualWorks coordinator whether a self-created/sample dataset is acceptable. If an official dataset is provided, replace the sample CSV and rerun the script before submission.
