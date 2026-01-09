import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

# Create Revenue column
df["Revenue"] = df["Quantity"] * df["Price"]

# Total sales
total_sales = df["Revenue"].sum()
print("Total Sales Revenue:", total_sales)

# Sales by category
category_sales = df.groupby("Category")["Revenue"].sum()
print("\nSales by Category:")
print(category_sales)

# Plot
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.show()
