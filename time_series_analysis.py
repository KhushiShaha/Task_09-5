
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Crime_Data_2023.csv")
df.columns = df.columns.str.strip().str.lower()

date_col = "dateend"
df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

df["month"] = df[date_col].dt.month
monthly_counts = df["month"].value_counts().sort_index()

plt.figure()
plt.plot(monthly_counts.index, monthly_counts.values)
plt.xlabel("Month")
plt.ylabel("Number of Crimes")
plt.title("Monthly Crime Trend - Syracuse 2023")
plt.savefig("monthly_crime_trend.png")
