import pandas as pd

# Load all 5 files from data folder
branches = pd.read_csv('data/erp_branches.csv')
products = pd.read_csv('data/erp_products.csv')
pos = pd.read_csv('data/pos_sales.csv')
stock = pd.read_csv('data/stock_counts.csv')
deliveries = pd.read_csv('data/supplier_deliveries.csv')

# Quick peek at each
print("=== BRANCHES ===")
print(branches.head())
print(branches.columns)
print(branches.shape)

print("\n=== PRODUCTS ===")
print(products.head())
print(products.columns)
print(products.shape)

print("\n=== POS ===")
print(pos.head())
print(pos.columns)
print(pos.shape)

print("\n=== STOCK COUNTS ===")
print(stock.head())
print(stock.columns)
print(stock.shape)

print("\n=== DELIVERIES ===")
print(deliveries.head())
print(deliveries.columns)
print(deliveries.shape)