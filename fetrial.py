import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv(r"D:\PYTHONPLACEMENT\customer_project\customer_purchase_data.csv")

# Quick check
print(df.head())

# Total revenue
total_revenue = df["PurchaseAmount"].sum()
print("Total Revenue:", total_revenue)

# Revenue by category
category_revenue = df.groupby("Category")["PurchaseAmount"].sum()
print(category_revenue)

# Plot category revenue
category_revenue.plot(kind='bar', title="Revenue by Product Category")
plt.ylabel("Revenue")
plt.show()

