import pandas as pd

print("Program started...\n")

# Load Excel dataset
df = pd.read_excel("data.xlsx")

print("Dataset Preview:")
print(df.head())

print("\nDataset Info:")
df.info()   # <-- NO print()

print("\nStatistical Summary:")
print(df.describe())

tourism_cols = ["culture", "adventure", "wildlife", "sightseeing", "history"]
# Find dominant tourism type per place
df["Dominant_Tourism"] = df[tourism_cols].idxmax(axis=1)

print("\nDominant Tourism Type by Place:")
print(df[["pName", "Dominant_Tourism"]])

tourism_totals = df[tourism_cols].sum()

print("\nOverall Tourism Score Distribution:")
print(tourism_totals)

import matplotlib.pyplot as plt

tourism_totals.plot(kind="bar")
plt.title("Tourism Type Strength in Nepal")
plt.xlabel("Tourism Type")
plt.ylabel("Total Score")
plt.xticks(rotation=0)
plt.show()

tourism_totals.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Tourism Type Contribution in Nepal")
plt.ylabel("")
plt.show()

import seaborn as sns

plt.figure(figsize=(10, 8))
sns.heatmap(
    df[tourism_cols],
    annot=True,
    cmap="YlGnBu",
    xticklabels=tourism_cols,
    yticklabels=df["pName"]
)

plt.title("Tourism Type Distribution by Place")
plt.xlabel("Tourism Type")
plt.ylabel("Place")
plt.show()

province_tourism = df.groupby("province")[tourism_cols].sum()

print("\nProvince-wise Tourism Distribution:")
print(province_tourism)

province_tourism.plot(kind="bar", figsize=(10,6))
plt.title("Province-wise Tourism Distribution")
plt.xlabel("Province")
plt.ylabel("Total Score")
plt.show()


