# ======================================================================
# Matplotlib - Scatter Plots
# ======================================================================

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("weights_and_heights.csv")

print(df.sample(10))

male_df = df[df["Gender"] == "Male"]
female_df = df[df["Gender"] == "Female"]

print(male_df.sample(10))
print()
print(female_df.sample(10))

male_sample = male_df.sample(200, random_state=42)

print(male_sample.describe())

# Plot the data using a scatter plot
print(plt.style.available)
plt.style.use("seaborn-v0_8-poster")
plt.title("Weight vs. Height for Males")
plt.xlabel("Weight (lbs)")
plt.ylabel("Height (in)")

plt.scatter(
    male_sample["Weight"], male_sample["Height"], color="blue", alpha=0.6, s=700
)

# Draw a horizontal and verticle line to show the median of the sample
plt.axvline(
    x=male_sample["Weight"].median(), color="black", linestyle="--", label="median"
)
plt.axhline(y=male_sample["Height"].median(), color="black", linestyle="--")


# Draw lines for mean
plt.axvline(x=male_sample["Weight"].mean(), color="brown", linestyle="--", label="mean")
plt.axhline(y=male_sample["Height"].mean(), color="brown", linestyle="--")

plt.legend()

plt.tight_layout()
plt.show()
