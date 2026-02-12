# Quick Start Guide

## Files Overview

| File | Purpose |
|------|---------|
| `customer_cleaning.py` | Original script (syntax error fixed) |
| `customer_cleaning_improved.py` | **RECOMMENDED** - Enhanced version with full error handling |
| `create_sample_data.py` | Generates sample dataset for testing |
| `marketing_campaign.csv` | Input data (raw customer data) |
| `clean_customer_personality.csv` | Output data (cleaned & processed) |
| `DEBUG_REPORT.md` | Detailed report of all issues found and fixed |

## Setup Instructions

### 1. Install Dependencies
```bash
pip install pandas numpy
```

### 2. Generate Sample Data (if needed)
```bash
python create_sample_data.py
```
This creates `marketing_campaign.csv` with realistic sample data.

### 3. Run the Cleaning Script

**Option A: Use Original Script**
```bash
python customer_cleaning.py
```

**Option B: Use Improved Script (Recommended)**
```bash
python customer_cleaning_improved.py
```

The improved version provides:
- ✓ Better error messages
- ✓ Detailed progress logging
- ✓ Proper exception handling
- ✓ Information about rows removed
- ✓ Data validation checks

## Data Cleaning Steps

The script performs these 13 steps:

1. **Load Dataset** - Read CSV with tab separator
2. **Inspect** - Display shape, dtypes, and sample rows
3. **Clean Column Names** - Lowercase, remove spaces, standardize
4. **Remove Duplicates** - Drop duplicate rows
5. **Handle Missing Values** - Fill nulls (income with median)
6. **Convert Dates** - Parse date strings to datetime
7. **Standardize Categories** - Title case and strip whitespace
8. **Regroup Categories** - Simplify marital status categories
9. **Convert Numeric Types** - Ensure proper data types
10. **Feature Engineering** - Create total_spend column
11. **Outlier Treatment** - Remove income outliers (IQR method)
12. **Validate Ages** - Remove invalid age entries (18-100)
13. **Quality Check** - Verify final data integrity

## Output

After running, check these files:
- `clean_customer_personality.csv` - Your cleaned dataset
- Console output shows statistics and validation results

## Example Output

```
✓ Dataset loaded successfully
✓ Columns normalized
✓ Rows after deduplication: 1000 (removed 0)
✓ Income: filled 50 missing values with median (60255.04)
✓ dt_customer converted to datetime
✓ customer_days feature created (from 1 to 729 days)
✓ Marital status regrouped
✓ Income outliers removed: 9 rows
✓ Age calculated from year_birth
✅ CLEANING COMPLETE
   Output file: clean_customer_personality.csv
   Rows: 991 | Columns: 16
```

## Troubleshooting

### File not found error
Make sure `marketing_campaign.csv` exists. Run `create_sample_data.py` first.

### ModuleNotFoundError: No module named 'pandas'
Install dependencies: `pip install pandas numpy`

### Wrong column names
The script normalizes all column names to lowercase with underscores.
Original `Year_Birth` → `year_birth`

## For Production Use

See recommendations in `DEBUG_REPORT.md` for:
- Adding logging framework
- Unit testing
- Data validation
- Configuration management
