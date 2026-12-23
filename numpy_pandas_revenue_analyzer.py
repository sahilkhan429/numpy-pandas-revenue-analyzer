import pandas as pd
import numpy as np

# Step 1: Create product sales data
data = {
    "product": ["Milk", "Bread", "Rice", "Sugar", "Oil"],
    "price": [120, 80, 250, 150, 300],
    "quantity": [10, 20, 5, 8, 4]
}

# Step 2: Create DataFrame
df = pd.DataFrame(data)

# Step 3: Convert numerical columns to NumPy array
sales_array = df[["price", "quantity"]].to_numpy()

# Step 4: Extract prices and quantities
prices = sales_array[:, 0]
quantities = sales_array[:, 1]

# Step 5: Calculate revenue using NumPy
revenue = prices * quantities

# Step 6: Add revenue to DataFrame
df["revenue"] = revenue

# Step 7: Calculate total and average revenue
total_revenue = np.sum(revenue)
average_revenue = np.mean(revenue)

# Step 8: Find highest revenue
highest_revenue_index = np.argmax(revenue)

highest_product = df.iloc[highest_revenue_index]

# Step 9: Display results
print("\nPRODUCT SALES REPORT")
print(df)

print("\nTotal Revenue:", total_revenue)
print("Average Revenue:", average_revenue)

print(
    "Highest Revenue Product:",
    highest_product["product"]
)

print(
    "Highest Revenue:",
    highest_product["revenue"]
)