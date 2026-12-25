import csv
from pathlib import Path
from collections import defaultdict
from decimal import Decimal
from datetime import date, datetime
from data_cleaning import clean_sales_data


BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "input" / "sales.csv"
OUTPUT_DIR = BASE_DIR / "output"


def write_csv(filename, headers, rows):
    with open(
        OUTPUT_DIR / filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)


def export_records(filename, records, headers):
    fields = list(headers)

    for row in records:
        for key in row:
            if key not in fields:
                fields.append(key)

    with open(
        OUTPUT_DIR / filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=fields
        )
        writer.writeheader()
        writer.writerows(records)


def export_reports():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    valid, invalid = clean_sales_data(INPUT_FILE)

    headers = [
        "Order_ID", "Date", "Product",
        "Category", "Quantity", "Unit_Price",
        "Region", "Discount", "Order_Status"
    ]

    export_records(
        "cleaned_sales.csv",
        valid,
        headers + ["Revenue"]
    )

    export_records(
        "invalid_records.csv",
        invalid,
        headers + ["Error"]
    )

    for column in ["Product", "Category", "Region"]:
        summary = defaultdict(Decimal)

        for row in valid:
            summary[row[column]] += Decimal(
                str(row["Revenue"])
            )

        rows = [
            (name, f"{revenue:.2f}")
            for name, revenue in sorted(
                summary.items(),
                key=lambda x: x[1],
                reverse=True
            )
        ]

        write_csv(
            f"revenue_by_{column.lower()}.csv",
            [column, "Revenue"],
            rows
        )

    monthly_sales = defaultdict(Decimal)

    for row in valid:
        order_date = row["Date"]

        if not isinstance(order_date, date):
            try:
                order_date = date.fromisoformat(order_date)
            except ValueError:
                order_date = datetime.strptime(
                    order_date, "%d/%m/%Y"
                ).date()

        month = order_date.strftime("%Y-%m")

        monthly_sales[month] += Decimal(
            str(row["Revenue"])
        )

    write_csv(
        "monthly_sales.csv",
        ["Month", "Revenue"],
        [
            (month, f"{revenue:.2f}")
            for month, revenue in sorted(
                monthly_sales.items()
            )
        ]
    )

    total_revenue = sum(
        (Decimal(str(row["Revenue"])) for row in valid),
        Decimal("0")
    )

    total_orders = len(valid)
    total_records = len(valid) + len(invalid)

    total_units = sum(
        int(row["Quantity"]) for row in valid
    )

    average_order = (
        total_revenue / total_orders
        if total_orders else Decimal("0")
    )

    valid_percentage = (
        total_orders / total_records * 100
        if total_records else 0
    )

    write_csv(
        "sales_summary.csv",
        ["Metric", "Value"],
        [
            ("Total Records", total_records),
            ("Valid Orders", total_orders),
            ("Invalid or Excluded Records", len(invalid)),
            ("Total Units Sold", total_units),
            ("Total Net Revenue", f"{total_revenue:.2f}"),
            ("Average Order Value", f"{average_order:.2f}"),
            ("Valid Record Percentage", f"{valid_percentage:.2f}%")
        ]
    )

    print("\nREPORT EXPORT SUCCESSFUL")
    print("=" * 45)

    filenames = [
        "cleaned_sales.csv",
        "invalid_records.csv",
        "revenue_by_product.csv",
        "revenue_by_category.csv",
        "revenue_by_region.csv",
        "monthly_sales.csv",
        "sales_summary.csv"
    ]

    for filename in filenames:
        print(f"Created: {filename}")

    print("=" * 45)
    print("Total reports generated: 7")
    print(f"Output folder: {OUTPUT_DIR}")


if __name__ == "__main__":
    export_reports()