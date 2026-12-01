
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

df["Date"] = pd.to_datetime(df["Date"])

daily = df.groupby("Date")["New_Cases"].sum().sort_index()
average = daily.rolling(window=7, min_periods=7).mean()

sns.set_theme(style="whitegrid")

plt.figure(figsize=(14, 6))

plt.plot(
    daily.index,
    daily.values,
    color="skyblue",
    alpha=0.5,
    label="Daily New Cases"
)

plt.plot(
    average.index,
    average.values,
    color="darkblue",
    linewidth=2,
    label="7-Day Moving Average"
)

plt.title("COVID-19 Waves in India",
          fontsize=16, fontweight="bold")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("line_plot.png", dpi=300)
plt.show()

print("Line plot generated successfully!")
print("Highest daily cases:", daily.max())
print("Date of highest daily cases:", daily.idxmax())
