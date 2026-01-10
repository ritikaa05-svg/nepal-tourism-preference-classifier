import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# 1. Load Dataset
# ----------------------https://github.com/ritikaa05-svg/tourism-analysis.git---------
df = pd.read_csv(r"C:\Users\Ritika Kunwar\OneDrive\Desktop\tourism trend\ImportExport Trade data Asia.csv")
print("Data loaded successfully ✅")

# -------------------------------
# 2. Inspect Dataset
# -------------------------------
print("\nFirst 5 rows:")
print(df.head())

print("\nColumn Names:")
print(df.columns)

# -------------------------------
# 3. Total Trade Value by Year
# -------------------------------
trade_by_year = df.groupby('YEAR')['TOTAL VALUE USD'].sum()
print("\nTotal Trade Value by Year:")
print(trade_by_year)

plt.figure(figsize=(8,5))
trade_by_year.plot(kind='bar', color='skyblue')
plt.title("Total Trade Value (USD) by Year")
plt.xlabel("Year")
plt.ylabel("Total Value (USD)")
plt.tight_layout()
plt.show()

# -------------------------------
# 4. Total Trade Value by Month
# -------------------------------
trade_by_month = df.groupby('MONTH')['TOTAL VALUE USD'].sum()
trade_by_month = trade_by_month.reindex([
    'January','February','March','April','May','June','July','August',
    'September','October','November','December'
])  # ensures proper month order

plt.figure(figsize=(10,5))
trade_by_month.plot(kind='bar', color='orange')
plt.title("Total Trade Value (USD) by Month")
plt.xlabel("Month")
plt.ylabel("Total Value (USD)")
plt.tight_layout()
plt.show()

# -------------------------------
# 5. Top Export Countries
# -------------------------------
top_countries = df.groupby('EXPORT COUNTRY')['TOTAL VALUE USD'].sum().sort_values(ascending=False)
print("\nTop Export Countries:")
print(top_countries.head(5))

plt.figure(figsize=(8,5))
top_countries.head(5).plot(kind='bar', color='green')
plt.title("Top 5 Export Countries")
plt.ylabel("Total Value (USD)")
plt.tight_layout()
plt.show()

# -------------------------------
# 6. Top Products by Trade Value
# -------------------------------
top_products = df.groupby('PRODUCT DESCRIPTION')['TOTAL VALUE USD'].sum().sort_values(ascending=False)
print("\nTop 5 Products by Trade Value:")
print(top_products.head(5))

plt.figure(figsize=(10,5))
top_products.head(5).plot(kind='bar', color='purple')
plt.title("Top 5 Products by Trade Value")
plt.ylabel("Total Value (USD)")
plt.tight_layout()
plt.show()

# -------------------------------
# 7. Optional: Correlation Analysis
# -------------------------------
numeric_cols = ['QUANTITY','GROSS WEIGHT KG','NET WEIGHT KG','TOTAL VALUE USD']
corr_matrix = df[numeric_cols].corr()

plt.figure(figsize=(6,5))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm')
plt.title("Correlation Between Numeric Trade Attributes")
plt.tight_layout()
plt.show()

print("\n--- Program Finished Successfully ---")
