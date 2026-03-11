import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sales_data.csv")

print("First 5 rows of dataset:")
print(df.head())

# Basic information
print("\nDataset Info:")
print(df.info())

# Checking missing values
print("\nMissing values:")
print(df.isnull().sum())

# Data cleaning
df = df.dropna()

# Example analysis
survival_by_gender = df.groupby("Sex")["Survived"].mean()

print("\nSurvival Rate by Gender:")
print(survival_by_gender)

# Visualization
sns.barplot(x=survival_by_gender.index, y=survival_by_gender.values)

plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Rate")

plt.show()

sns.histplot(df["Age"])

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of People")

plt.show()