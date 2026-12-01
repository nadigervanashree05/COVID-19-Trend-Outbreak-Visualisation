
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_excel(
    "India_COVID_District_Data.xlsx",
    sheet_name="COVID_Data"
)

# Clean data
cases = df["New_Cases"].dropna()
cases = cases[cases >= 0]

# Apply log transformation
log_cases = np.log1p(cases)

# Set plot style
sns.set_theme(style="whitegrid")

# Create histogram
plt.figure(figsize=(11, 6))

sns.histplot(
    x=log_cases,
    bins=40,
    color="royalblue",
    edgecolor="black",
    alpha=0.8
)

plt.title(
    "Distribution of COVID-19 New Cases (Log Scale)",
    fontsize=15
)
plt.xlabel("Log(1 + Number of New Cases)")
plt.ylabel("Frequency")

plt.tight_layout()

# Save graph
plt.savefig("improved_histogram.png", dpi=300)

plt.show()

# Display statistics
print("Improved histogram generated successfully!")
print("Total observations:", len(cases))
print("Mean:", round(cases.mean(), 2))
print("Median:", round(cases.median(), 2))
print("Maximum:", cases.max())
