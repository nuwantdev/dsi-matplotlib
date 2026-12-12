# ======================================================================
# Matplotlib - Histograms
# Helps to vizualize the spread of the datapoints
# ======================================================================

import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("weights_and_heights.csv")
print(df.sample(10))

_, mean, std, *_ = df.describe().iterrows()
print("Mean: ", mean)
print("Std: ", std)

male_df = df[df["Gender"] == "Male"]
female_df = df[df["Gender"] == "Female"]

print(plt.style.available)
plt.style.use("seaborn-v0_8-poster")

plt.hist(
    male_df["Height"],
    bins=20,
    edgecolor="black",
    alpha=0.5,
    label="Male",
    color="royalblue",
)
plt.hist(
    female_df["Height"],
    bins=20,
    edgecolor="black",
    alpha=0.5,
    label="Female",
    color="magenta",
)
plt.title("Distribution of Body Weight by Gender")
plt.xlabel("Weight (lbs)")
plt.ylabel("Frequency")
plt.legend()

plt.tight_layout()
plt.show()
