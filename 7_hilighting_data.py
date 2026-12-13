# ======================================================================
# Matplotlib - Hilighting Data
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

print()
print("==" * 40)
print("MALE SAMPLE")
print(male_sample)

# Plot the data using a scatter plot
print(plt.style.available)
plt.style.use("seaborn-v0_8-poster")
plt.title("Weight vs. Height for Males")
plt.xlabel("Weight (lbs)")
plt.ylabel("Height (in)")

special_data_point = male_sample.loc[[705]]
print()
print("Special Data Point: ", special_data_point)
print()

plt.scatter(
    male_sample["Weight"], male_sample["Height"], color="blue", alpha=0.6, s=700
)
plt.scatter(
    special_data_point["Weight"],
    special_data_point["Height"],
    color="red",
    s=700,
    edgecolors="pink",
    linewidths=2,
)
plt.scatter(
    special_data_point["Weight"],
    special_data_point["Height"],
    color="pink",
    s=250,
    marker="x",
)

# Draw a horizontal and verticle line to show the median of the sample
plt.axvline(x=male_sample["Weight"].median(), color="black", linestyle="--")
plt.axhline(y=male_sample["Height"].median(), color="black", linestyle="--")


plt.tight_layout()
plt.show()
