import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

df["Date"] = pd.to_datetime(df["Date"])

latest_date = df["Date"].max()
latest = df[df["Date"] == latest_date]

state_cases = (
    latest.groupby("State")["Confirmed"]
    .sum()
    .sort_values(ascending=False)
)

top_5 = state_cases.head(5)
other_cases = state_cases.iloc[5:].sum()

pie_data = pd.concat([
    top_5,
    pd.Series({"Other States": other_cases})
])

plt.figure(figsize=(10, 8))

plt.pie(
    pie_data.values,
    labels=pie_data.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=[0.04] * len(pie_data),
    shadow=False,
    pctdistance=0.75,
    textprops={"fontsize": 10}
)

plt.title("State-wise Share of Confirmed COVID-19 Cases",
          fontsize=15, fontweight="bold")

plt.tight_layout()
plt.savefig("pie_chart.png", dpi=300)
plt.show()

print("State-wise percentage contribution:")
print((pie_data / pie_data.sum() * 100).round(2))
