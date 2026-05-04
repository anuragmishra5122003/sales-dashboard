import pandas as pd
import matplotlib.pyplot as plt

# =========================================
# LOAD DATASET
# =========================================

df = pd.read_csv("sales_data.csv")

# =========================================
# CLEAN DATA
# =========================================

# Remove duplicates
df.drop_duplicates(inplace=True)

# Remove missing values
df.dropna(inplace=True)

# Convert dates
df['order_date'] = pd.to_datetime(
    df['order_date'],
    format='mixed',
    dayfirst=True
)

df['ship_date'] = pd.to_datetime(
    df['ship_date'],
    format='mixed',
    dayfirst=True
)

# Convert sales column into numeric
df['sales'] = pd.to_numeric(
    df['sales'],
    errors='coerce'
)

# Remove invalid sales rows
df.dropna(subset=['sales'], inplace=True)

# =========================================
# CREATE MONTH-YEAR COLUMN
# =========================================

df['month_year'] = df['order_date'].dt.to_period('M')

# =========================================
# KPI ANALYSIS
# =========================================

total_sales = df['sales'].sum()

total_profit = df['profit'].sum()

total_orders = df['order_id'].nunique()

average_order_value = total_sales / total_orders

# =========================================
# PRINT KPI RESULTS
# =========================================

print("\n========== SALES DASHBOARD ==========")

print(f"\nTotal Sales: ${total_sales:,.2f}")

print(f"\nTotal Profit: ${total_profit:,.2f}")

print(f"\nTotal Orders: {total_orders}")

print(f"\nAverage Order Value: ${average_order_value:,.2f}")

# =========================================
# MONTHLY REVENUE ANALYSIS
# =========================================

monthly_sales = df.groupby(
    'month_year'
)['sales'].sum()

print("\n========== MONTHLY SALES ==========")

print(monthly_sales)

# =========================================
# MONTHLY SALES CHART
# =========================================

monthly_sales.plot(
    kind='line',
    figsize=(12, 6),
    marker='o'
)

plt.title("Monthly Revenue Trend")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.grid(True)

plt.tight_layout()

plt.savefig("charts/monthly_revenue.png")

plt.show()

# =========================================
# TOP SELLING PRODUCTS
# =========================================

top_products = df.groupby(
    'product_name'
)['sales'].sum().sort_values(
    ascending=False
).head(10)

print("\n========== TOP SELLING PRODUCTS ==========")

print(top_products)

# =========================================
# TOP PRODUCTS CHART
# =========================================

top_products.plot(
    kind='bar',
    figsize=(12, 6)
)

plt.title("Top 10 Selling Products")

plt.xlabel("Product Name")

plt.ylabel("Total Sales")

plt.xticks(rotation=75)

plt.tight_layout()

plt.savefig("charts/top_products.png")

plt.show()

# =========================================
# REGION PERFORMANCE ANALYSIS
# =========================================

region_sales = df.groupby(
    'region'
)['sales'].sum().sort_values(
    ascending=False
)

print("\n========== REGION PERFORMANCE ==========")

print(region_sales)

best_region = region_sales.idxmax()

best_region_sales = region_sales.max()

print(f"\nBest Performing Region: {best_region}")

print(f"Total Sales in Best Region: ${best_region_sales:,.2f}")

# =========================================
# REGION SALES CHART
# =========================================

region_sales.plot(
    kind='bar',
    figsize=(10, 6)
)

plt.title("Sales by Region")

plt.xlabel("Region")

plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/region_sales.png")

plt.show()

# =========================================
# PROFIT ANALYSIS
# =========================================

category_profit = df.groupby(
    'category'
)['profit'].sum().sort_values(
    ascending=False
)

print("\n========== PROFIT BY CATEGORY ==========")

print(category_profit)

best_category = category_profit.idxmax()

best_category_profit = category_profit.max()

print(f"\nMost Profitable Category: {best_category}")

print(f"Profit Earned: ${best_category_profit:,.2f}")

# =========================================
# LOSS-MAKING PRODUCTS
# =========================================

loss_products = df.groupby(
    'product_name'
)['profit'].sum().sort_values().head(10)

print("\n========== TOP LOSS-MAKING PRODUCTS ==========")

print(loss_products)

# =========================================
# CATEGORY PROFIT CHART
# =========================================

category_profit.plot(
    kind='bar',
    figsize=(10, 6)
)

plt.title("Profit by Category")

plt.xlabel("Category")

plt.ylabel("Profit")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("charts/category_profit.png")

plt.show()

# =========================================
# CUSTOMER ANALYSIS
# =========================================

top_customers = df.groupby(
    'customer_name'
)['sales'].sum().sort_values(
    ascending=False
).head(10)

print("\n========== TOP CUSTOMERS ==========")

print(top_customers)

# =========================================
# REPEAT CUSTOMERS
# =========================================

repeat_customers = df['customer_name'].value_counts()

repeat_customers = repeat_customers[
    repeat_customers > 1
]

print("\n========== REPEAT CUSTOMERS ==========")

print(repeat_customers.head(10))

# =========================================
# TOP CUSTOMERS CHART
# =========================================

top_customers.plot(
    kind='bar',
    figsize=(12, 6)
)

plt.title("Top 10 Customers by Sales")

plt.xlabel("Customer Name")

plt.ylabel("Total Sales")

plt.xticks(rotation=75)

plt.tight_layout()

plt.savefig("charts/top_customers.png")

plt.show()

# =========================================
# SHIPPING MODE ANALYSIS
# =========================================

shipping_sales = df.groupby(
    'ship_mode'
)['sales'].sum().sort_values(
    ascending=False
)

print("\n========== SHIPPING MODE PERFORMANCE ==========")

print(shipping_sales)

# =========================================
# SHIPPING MODE CHART
# =========================================

shipping_sales.plot(
    kind='pie',
    figsize=(8, 8),
    autopct='%1.1f%%'
)

plt.title("Sales Distribution by Shipping Mode")

plt.ylabel("")

plt.tight_layout()

plt.savefig("charts/shipping_mode_sales.png")

plt.show()

# =========================================
# MARKET ANALYSIS
# =========================================

market_sales = df.groupby(
    'market'
)['sales'].sum().sort_values(
    ascending=False
)

print("\n========== MARKET PERFORMANCE ==========")

print(market_sales)

# =========================================
# MARKET SALES CHART
# =========================================

market_sales.plot(
    kind='bar',
    figsize=(12, 6)
)

plt.title("Sales by Market")

plt.xlabel("Market")

plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("charts/market_sales.png")

plt.show()

# =========================================
# EXECUTIVE SUMMARY
# =========================================

print("\n========== EXECUTIVE SUMMARY ==========")

print(f"""
1. Total Revenue Generated:
   ${total_sales:,.2f}

2. Total Profit Earned:
   ${total_profit:,.2f}

3. Best Performing Region:
   {best_region}

4. Most Profitable Category:
   {best_category}

5. Total Unique Orders:
   {total_orders}

6. Average Order Value:
   ${average_order_value:,.2f}
""")

print("\nDashboard analysis completed successfully!")

print("\nAll charts saved inside the 'charts' folder.")