"""
computeSales.py

Computes total cost of sales using a product catalogue.
"""

import json
import sys
import time


def load_json(file_path):
    """Load JSON file safely."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception:
        return None


def load_catalogue(file_path):
    """Return dict {product: price}."""
    data = load_json(file_path)
    catalogue = {}

    if isinstance(data, list):
        for item in data:
            if "title" in item and "price" in item:
                catalogue[item["title"]] = float(item["price"])

    return catalogue


def compute_total(catalogue, sales):
    """Compute total cost."""
    total = 0.0
    if not isinstance(sales, list):
        return total

    for sale in sales:
        if "product" in sale and "quantity" in sale:
            product = sale["product"]
            quantity = float(sale["quantity"])
            if product in catalogue:
                total += catalogue[product] * quantity

    return total


def main():
    """Main program."""
    if len(sys.argv) != 3:
        print("Usage: python3 computeSales.py <catalogue> <sales>")
        return

    start = time.time()

    catalogue = load_catalogue(sys.argv[1])
    sales = load_json(sys.argv[2])

    total = compute_total(catalogue, sales)
    elapsed = time.time() - start

    result = (
        "SALES RESULTS\n"
        "-------------\n"
        f"Total cost: {total:.2f}\n"
        f"Elapsed time: {elapsed:.4f} seconds\n"
    )

    print(result)

    with open("SalesResults.txt", "w", encoding="utf-8") as file:
        file.write(result)

if __name__ == "__main__":
    main()
