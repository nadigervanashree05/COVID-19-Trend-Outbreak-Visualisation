import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

df["Date"] = pd.to_datetime(df["Date"])

# Get the last available date of each month
df["Month"] = df["Date"].dt.to_period("M")

month_end = df.groupby("Month")["Date"].max()

monthly = df[
    df.apply(
        lambda row: row["Date"] == month_end[row["Month"]],
        axis=1
    )
]

# Calculate monthly cumulative totals
totals = monthly.groupby("Month")[
    ["Confirmed", "Recovered", "Deceased"]
].sum()

# Calculate rates
totals["Recovery_Rate"] = (
    totals["Recovered"] / totals["Confirmed"] * 100
)

totals["Death_Rate"] = (
    totals["Deceased"] / totals["Confirmed"] * 100
)

print("RECOVERY AND DEATH RATE ANALYSIS")
print(totals[["Recovery_Rate", "Death_Rate"]])

# Plot graph
totals[["Recovery_Rate", "Death_Rate"]].plot(
    figsize=(10, 5),
    marker="o"
)

plt.title("COVID-19 Recovery Rate vs Death Rate")
plt.xlabel("Month")
plt.ylabel("Rate (%)")
plt.grid()
plt.tight_layout()
plt.show()