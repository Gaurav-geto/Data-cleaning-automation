import pandas as pd
import matplotlib.pyplot as plt
import os

# =====================================
# Create folders automatically
# =====================================

os.makedirs("data", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# =====================================
# Load Dataset
# =====================================

print("Loading dataset...")

df = pd.read_csv("data/raw_sales_data.csv")

print("\nOriginal Dataset:")
print(df)

# =====================================
# Check Missing Values
# =====================================

print("\nMissing Values:")
print(df.isnull().sum())

# =====================================
# Fill Missing Customer Names
# =====================================

df["Customer"] = df["Customer"].fillna("Unknown")

# =====================================
# Fill Missing Sales with Average
# =====================================

average_sales = df["Sales"].mean()

df["Sales"] = df["Sales"].fillna(average_sales)

# =====================================
# Remove Duplicates
# =====================================

before_duplicates = len(df)

df = df.drop_duplicates()

after_duplicates = len(df)

duplicates_removed = before_duplicates - after_duplicates

# =====================================
# Standardize City Names
# =====================================

df["City"] = df["City"].str.title()

# =====================================
# Generate Statistics
# =====================================

total_orders = len(df)
total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()
highest_sale = df["Sales"].max()
lowest_sale = df["Sales"].min()

city_sales = df.groupby("City")["Sales"].sum()

# =====================================
# Save Cleaned Dataset
# =====================================

cleaned_file = "data/cleaned_sales_data.csv"

df.to_csv(cleaned_file, index=False)

print(f"\nCleaned data saved to: {cleaned_file}")

# =====================================
# Create Visualization
# =====================================

plt.figure(figsize=(8, 5))

city_sales.plot(kind="bar")

plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Total Sales")

plt.tight_layout()

chart_file = "reports/sales_chart.png"

plt.savefig(chart_file)

print(f"Chart saved to: {chart_file}")

# =====================================
# Generate Report
# =====================================

report = f"""
=========================================
        SALES REPORT
=========================================

Total Orders      : {total_orders}
Total Sales       : ₹{total_sales:.2f}
Average Sale      : ₹{average_sales:.2f}
Highest Sale      : ₹{highest_sale:.2f}
Lowest Sale       : ₹{lowest_sale:.2f}

Duplicates Removed: {duplicates_removed}

-----------------------------------------
Sales by City
-----------------------------------------

{city_sales.to_string()}

=========================================
"""

report_file = "reports/summary_report.txt"

with open(report_file, "w", encoding="utf-8") as file:
    file.write(report)

print(f"Report saved to: {report_file}")

# =====================================
# Display Results
# =====================================

print("\n")
print(report)

print("\nAutomation Completed Successfully!")