import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path


def clean_sales_data(file_path):
    valid_records = []
    invalid_records = []
    seen_orders = set()

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                if any(not value or not value.strip()
                       for value in row.values()):
                    raise ValueError("Missing values")

                order_id = row["Order_ID"].strip()

                # Validate and standardize date
                date_text = row["Date"].strip()

                try:
                    order_date = datetime.strptime(
                        date_text, "%Y-%m-%d"
                    )
                except ValueError:
                    order_date = datetime.strptime(
                        date_text, "%d/%m/%Y"
                    )

                quantity = int(row["Quantity"])
                price = Decimal(row["Unit_Price"])
                discount = Decimal(row["Discount"])
                status = row["Order_Status"].strip().title()

                # Validate quantity
                if quantity <= 0:
                    raise ValueError("Invalid quantity")

                # Validate price
                if not price.is_finite() or price <= 0:
                    raise ValueError("Invalid price")

                # Validate discount
                if not discount.is_finite() or not 0 <= discount <= 100:
                    raise ValueError("Invalid discount")

                # Detect duplicate orders
                if order_id in seen_orders:
                    raise ValueError("Duplicate order")

                # Validate order status
                if status not in ["Completed", "Cancelled", "Returned"]:
                    raise ValueError("Invalid order status")

                # Exclude cancelled and returned orders
                if status != "Completed":
                    raise ValueError(f"Order {status}")

                # Calculate revenue
                gross_revenue = quantity * price
                net_revenue = gross_revenue * (
                    1 - discount / 100
                )

                row["Order_ID"] = order_id
                row["Date"] = order_date.strftime("%Y-%m-%d")
                row["Quantity"] = quantity
                row["Unit_Price"] = price
                row["Discount"] = discount
                row["Order_Status"] = status
                row["Revenue"] = net_revenue.quantize(
                    Decimal("0.01")
                )

                seen_orders.add(order_id)
                valid_records.append(row)

            except (ValueError, InvalidOperation, KeyError,
                    TypeError, AttributeError) as error:
                row["Error"] = str(error)
                invalid_records.append(row)

    return valid_records, invalid_records


if __name__ == "__main__":
    file_path = Path(__file__).parent / "input" / "sales.csv"

    valid, invalid = clean_sales_data(file_path)

    print("DATA CLEANING REPORT")
    print("=" * 45)

    print("Total records:", len(valid) + len(invalid))
    print("Valid records:", len(valid))
    print("Invalid or excluded records:", len(invalid))

    total_revenue = sum(
        row["Revenue"] for row in valid
    )

    print(f"Total net revenue: {total_revenue:,.2f}")

    print("\nINVALID OR EXCLUDED RECORDS")
    print("=" * 45)

    for row in invalid:
        print(
            f"Order {row.get('Order_ID')}: "
            f"{row['Error']}"
        )