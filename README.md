# Sales Data Analysis System - Project 05

## Project Overview
A Python-based sales data analysis system that automates data cleaning, validation, net revenue calculation, sales performance analysis and CSV report generation.

## Technologies Used
- Python
- CSV
- Pathlib
- Collections
- Decimal
- Datetime
- Unittest
- Visual Studio Code

## Key Features
- Automated sales data cleaning
- Missing and invalid value detection
- Duplicate order detection
- Date and discount validation
- Cancelled and returned order exclusion
- Net revenue calculation
- Product-wise sales analysis
- Category-wise sales analysis
- Region-wise sales analysis
- Monthly sales performance analysis
- Automated business insights
- Automated CSV report generation
- Unit testing

## Project Results
- Total records processed: 25
- Valid records: 16
- Invalid or excluded records: 9
- Valid record percentage: 64%
- Excluded record percentage: 36%
- Total net revenue: 418,390.00
- Highest revenue product: Laptop
- Top category: Electronics
- Top performing region: South
- Highest revenue month: January 2026
- CSV reports generated: 7
- Unit tests passed: 5/5

## Business Insights
- Electronics revenue: 368,750.00
- Accessories revenue: 49,640.00
- South region revenue: 122,320.00
- North region revenue: 121,900.00
- East region revenue: 113,670.00
- West region revenue: 60,500.00
- January revenue: 375,870.00
- February revenue: 42,520.00

## Project Structure

    Project 05/
        data_cleaning.py
        sales_report.py
        export_report.py
        main.py
        README.md
        input/
            sales.csv
        output/
            cleaned_sales.csv
            invalid_records.csv
            revenue_by_product.csv
            revenue_by_category.csv
            revenue_by_region.csv
            monthly_sales.csv
            sales_summary.csv
        tests/
            test_sales.py

## Requirements
- Python 3
- No external Python packages required

## How to Run

Run the complete project:

    python main.py

Run unit tests:

    python -m unittest discover -s tests -v

## Output Files
- cleaned_sales.csv
- invalid_records.csv
- revenue_by_product.csv
- revenue_by_category.csv
- revenue_by_region.csv
- monthly_sales.csv
- sales_summary.csv

## Author
Randheer Putta

## Conclusion
This project demonstrates Python programming, data processing, exception handling, data validation, modular development, business analytics, automated reporting and software testing.