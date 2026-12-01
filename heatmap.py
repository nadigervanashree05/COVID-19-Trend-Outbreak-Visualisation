import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Create month column
df["Month"] = df["Date"].dt.strftime("%Y-%m")

# Calculate state-wise monthly cases
monthly_state = df.pivot_table(
    index="State",
    columns="Month",
    values="New_Cases",
    aggfunc="sum"
)

# Create heatmap
plt.figure(figsize=(18, 10))

sns.heatmap(
    monthly_state,
    cmap="YlOrRd",
    linewidths=0.2,
    linecolor="white"
)

plt.title("State-wise Monthly COVID-19 Cases")
plt.xlabel("Month")
plt.ylabel("State")

plt.tight_layout()
plt.savefig("heatmap_plot.png", dpi=300)
plt.show()

print("Heatmap generated successfully!")