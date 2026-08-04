import csv

inventory = []
restock_items = []

# Read CSV
with open("inventory.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        item = {
            "item_name": row["item_name"],
            "current_quantity": int(row["current_quantity"]),
            "reorder_threshold": int(row["reorder_threshold"])
        }
        inventory.append(item)

# Check stock
for item in inventory:
    qty = item["current_quantity"]
    threshold = item["reorder_threshold"]

    if qty < threshold:
        if qty <= threshold * 0.25:
            priority = "Critical"
        else:
            priority = "Low"

        reorder_qty = threshold - qty + 10

        restock_items.append({
            "Item": item["item_name"],
            "Current": qty,
            "Threshold": threshold,
            "Priority": priority,
            "Reorder": reorder_qty
        })

# Print Report
print("=" * 50)
print("RESTOCK REPORT")
print("=" * 50)

for item in restock_items:
    print(
        f"{item['Item']} | "
        f"Current: {item['Current']} | "
        f"Threshold: {item['Threshold']} | "
        f"Priority: {item['Priority']} | "
        f"Reorder: {item['Reorder']}"
    )
with open("restock_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Item", "Current", "Threshold", "Priority", "Reorder"]
    )

    writer.writeheader()
    writer.writerows(restock_items)

print("\nrestock_report.csv created successfully!")   
print("\n" + "=" * 50)
print("SIMULATED EMAIL ALERT")
print("=" * 50)

print("Subject: Inventory Restock Alert\n")
print("The following items need restocking:\n")

for item in restock_items:
    print(f"- {item['Item']} ({item['Priority']})")
    print(f"  Current Stock : {item['Current']}")
    print(f"  Reorder Qty   : {item['Reorder']}\n") 