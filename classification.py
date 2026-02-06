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

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
tourism_cols = ["culture", "adventure", "wildlife", "sightseeing", "history"]

X = df[tourism_cols]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
kmeans = KMeans(n_clusters=4, random_state=42)
df["Tourism_Cluster"] = kmeans.fit_predict(X_scaled)
print("\nTourism Classification Based on People Preferences:")
print(df[["pName", "Tourism_Cluster"]])

cluster_profile = df.groupby("Tourism_Cluster")[tourism_cols].mean()

print("\nCluster-wise Tourism Preference Profile:")
print(cluster_profile)

def label_cluster(row):
    if row["wildlife"] > row[["culture", "adventure", "sightseeing", "history"]].mean():
        return "Wildlife Preference"
    elif row["adventure"] > row[["culture", "wildlife", "sightseeing", "history"]].mean():
        return "Adventure Preference"
    elif row["culture"] + row["history"] > row[["adventure", "wildlife", "sightseeing"]].sum():
        return "Culture & History Preference"
    else:
        return "Mixed Tourism Preference"


cluster_profile["Preference_Type"] = cluster_profile.apply(label_cluster, axis=1)

print("\nCluster Interpretation:")
print(cluster_profile)

cluster_label_map = cluster_profile["Preference_Type"].to_dict()

df["Tourism_Preference_Type"] = df["Tourism_Cluster"].map(cluster_label_map)

print("\nFinal Classification of Places:")
print(df[["pName", "Tourism_Preference_Type"]])

import matplotlib.pyplot as plt

plt.figure(figsize=(8,6))
plt.scatter(X_scaled[:, 0], X_scaled[:, 1], c=df["Tourism_Cluster"])
plt.xlabel("Culture Preference (Scaled)")
plt.ylabel("Adventure Preference (Scaled)")
plt.title("Tourism Classification Based on People Preferences")
plt.show()

