import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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
    .head(10)
)

sns.set_theme(style="whitegrid")

plt.figure(figsize=(12, 7))

sns.barplot(
    x=state_cases.values,
    y=state_cases.index,
    color="steelblue"
)

plt.title("Top 10 COVID-19 Affected States",
          fontsize=16, fontweight="bold")
plt.xlabel("Confirmed Cases")
plt.ylabel("State")

for i, value in enumerate(state_cases.values):
    plt.text(value, i, f" {value:,.0f}", va="center", fontsize=9)

plt.tight_layout()
plt.savefig("bar_plot.png", dpi=300)
plt.show()

print("\nTop 10 Affected States:")
print(state_cases)
