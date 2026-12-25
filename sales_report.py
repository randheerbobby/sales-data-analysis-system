from pathlib import Path
from collections import defaultdict
from decimal import Decimal
from datetime import datetime, date
from data_cleaning import clean_sales_data


def generate_sales_report(records):
    product_sales = defaultdict(Decimal)
    category_sales = defaultdict(Decimal)
    region_sales = defaultdict(Decimal)
    monthly_sales = defaultdict(Decimal)

    total_revenue = Decimal("0")
    total_quantity = 0

    for row in records:
        revenue = Decimal(str(row["Revenue"]))
        quantity = int(row["Quantity"])

        order_date = row["Date"]

        if not isinstance(order_date, date):
            try:
                order_date = date.fromisoformat(order_date)
            except ValueError:
                order_date = datetime.strptime(
                    order_date, "%d/%m/%Y"
                ).date()

        month = order_date.strftime("%Y-%m")

        product_sales[row["Product"]] += revenue
        category_sales[row["Category"]] += revenue
        region_sales[row["Region"]] += revenue
        monthly_sales[month] += revenue

        total_revenue += revenue
        total_quantity += quantity

    total_orders = len(records)

    average_order_value = (
        total_revenue / total_orders
        if total_orders else Decimal("0")
    )

    print("\nSALES PERFORMANCE REPORT")
    print("=" * 45)

    print(f"Total Net Revenue: {total_revenue:,.2f}")
    print(f"Total Valid Orders: {total_orders}")
    print(f"Total Units Sold: {total_quantity}")
    print(f"Average Order Value: {average_order_value:,.2f}")

    print("\nREVENUE BY PRODUCT")
    print("-" * 45)

    for product, revenue in sorted(
        product_sales.items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"{product}: {revenue:,.2f}")

    print("\nREVENUE BY CATEGORY")
    print("-" * 45)

    for category, revenue in sorted(
        category_sales.items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"{category}: {revenue:,.2f}")

    print("\nREVENUE BY REGION")
    print("-" * 45)

    for region, revenue in sorted(
        region_sales.items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"{region}: {revenue:,.2f}")

    print("\nMONTHLY SALES PERFORMANCE")
    print("-" * 45)

    for month, revenue in sorted(monthly_sales.items()):
        print(f"{month}: {revenue:,.2f}")

    print("\nKEY BUSINESS INSIGHTS")
    print("-" * 45)

    if records:
        top_product = max(product_sales, key=product_sales.get)
        top_category = max(category_sales, key=category_sales.get)
        top_region = max(region_sales, key=region_sales.get)
        top_month = max(monthly_sales, key=monthly_sales.get)

        print(f"Best Selling Product by Revenue: {top_product}")
        print(f"Top Category: {top_category}")
        print(f"Top Performing Region: {top_region}")
        print(f"Highest Revenue Month: {top_month}")

    print("=" * 45)


if __name__ == "__main__":
    file_path = Path(__file__).parent / "input" / "sales.csv"

    valid, invalid = clean_sales_data(file_path)

    generate_sales_report(valid)