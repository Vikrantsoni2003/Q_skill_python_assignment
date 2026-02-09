import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Load CSV file
df = pd.read_csv("data.csv")
print("Dataset Preview:")
print(df.head())

# Data Analysis
avg_salary = df["Salary"].mean()
print("\nAverage Salary:", avg_salary)

# Bar Chart
plt.figure()
plt.bar(df["Name"], df["Salary"])
plt.xlabel("Name")
plt.ylabel("Salary")
plt.title("Salary Distribution")
plt.show()

# Scatter Plot
plt.figure()
plt.scatter(df["Experience"], df["Salary"])
plt.xlabel("Experience (Years)")
plt.ylabel("Salary")
plt.title("Experience vs Salary")
plt.show()

# Heatmap
corr = df.corr()
plt.figure()
plt.imshow(corr, cmap="coolwarm")
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.show()