
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

df["Date"] = pd.to_datetime(df["Date"])

latest_date = df["Date"].max()
latest = df[df["Date"] == latest_date]

columns = [
    "Confirmed",
    "Recovered",
    "Deceased",
    "Tested"
]

data = latest[columns].dropna()

# Remove negative values
data = data[(data >= 0).all(axis=1)]

# Select a sample for faster plotting
data = data.sample(
    n=min(500, len(data)),
    random_state=42
)

# Log transformation
data = np.log1p(data)

sns.set_theme(style="whitegrid")

plot = sns.pairplot(
    data,
    diag_kind="hist",
    corner=True,
    plot_kws={"alpha": 0.6, "s": 25}
)

plot.fig.suptitle(
    "Pair Plot of COVID-19 Variables (Log Scale)",
    fontsize=15,
    fontweight="bold",
    y=1.02
)

plot.savefig("pair_plot.png", dpi=300)
plt.show()

print("Pair plot generated successfully!")
print("Records analysed:", len(data))
