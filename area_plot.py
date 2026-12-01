
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns

df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

df["Date"] = pd.to_datetime(df["Date"])

daily = df.groupby("Date")["New_Cases"].sum().sort_index()

monthly = daily.resample("MS").sum()

sns.set_theme(style="whitegrid")

plt.figure(figsize=(13, 6))

plt.fill_between(
    monthly.index,
    monthly.values,
    color="cornflowerblue",
    alpha=0.35
)

plt.plot(
    monthly.index,
    monthly.values,
    color="darkblue",
    marker="o",
    linewidth=2,
    label="Monthly New Cases"
)

plt.title("Monthly COVID-19 Cases in India",
          fontsize=16, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total New Cases")

plt.gca().xaxis.set_major_formatter(
    mdates.DateFormatter("%b %Y")
)

plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("area_plot.png", dpi=300)
plt.show()

print("\nMonthly COVID-19 Cases:")
print(monthly)

print("\nHighest monthly cases:", monthly.max())
print("Peak month:", monthly.idxmax().strftime("%B %Y"))

