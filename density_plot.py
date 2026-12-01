import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

# Remove missing and negative values
cases = df["New_Cases"].dropna()
cases = cases[cases >= 0]

# Apply log transformation
log_cases = np.log1p(cases)

# Set plot style
sns.set_theme(style="whitegrid")

# Create density plot
plt.figure(figsize=(11, 6))

sns.kdeplot(
    x=log_cases,
    fill=True,
    color="blue",
    linewidth=2
)

plt.title("Density Distribution of COVID-19 New Cases (Log Scale)")
plt.xlabel("Log(1 + New Cases)")
plt.ylabel("Density")

plt.tight_layout()

# Save graph
plt.savefig("improved_density_plot.png", dpi=300)

plt.show()

print("Improved density plot generated successfully!")
print("Total observations:", len(cases))
print("Mean new cases:", round(cases.mean(), 2))
print("Median new cases:", round(cases.median(), 2))
print("Maximum new cases:", cases.max())
