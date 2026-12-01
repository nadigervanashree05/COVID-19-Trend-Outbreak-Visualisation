import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

cases = df["New_Cases"].dropna()
cases = cases[cases >= 0]

# Log transformation
log_cases = np.log1p(cases)

sns.set_theme(style="whitegrid")

plt.figure(figsize=(11, 6))

sns.boxplot(
    y=log_cases,
    color="lightblue",
    width=0.4
)

plt.title("Distribution and Outliers of COVID-19 New Cases",
          fontsize=15, fontweight="bold")
plt.ylabel("Log(1 + New Cases)")

plt.tight_layout()
plt.savefig("box_plot.png", dpi=300)
plt.show()

print("Box plot generated successfully!")
print("Median cases:", cases.median())
print("Maximum cases:", cases.max())
