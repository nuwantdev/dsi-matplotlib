# ======================================================================
# Matplotlib - Saving Plots
# To save a plot, we can use savefig() method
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
# plt.scatter(
#     special_data_point["Weight"],
#     special_data_point["Height"],
#     color="pink",
#     s=250,
#     marker="x",
# )

male_weight_median = male_sample["Weight"].median()
male_height_median = male_sample["Height"].median()
male_weight_min = male_sample["Weight"].min()
male_height_min = male_sample["Height"].min()

# Draw a horizontal and verticle line to show the median of the sample
plt.axvline(x=male_weight_median, color="black", linestyle="--")
plt.axhline(y=male_height_median, color="black", linestyle="--")

# Adding text is call 'annotating'
# plt.annotate(text="Median Weight", xy=(190,60))
plt.annotate(
    text=f"Median Weight ({round(male_weight_median)} lbs)",
    xy=(male_weight_median, male_height_min),
    xytext=(20, -20),
    textcoords="offset pixels",
    fontsize=12,
)

plt.annotate(
    text=f"Median Height ({round(male_height_median)} in)",
    xy=(male_weight_min, male_height_median),
    xytext=(-20, 20),
    textcoords="offset pixels",
    fontsize=12,
)

plt.annotate(
    text="Patient 705",
    xy=(special_data_point["Weight"].iloc[0], special_data_point["Height"].iloc[0]),
    xytext=(140, 74),
    fontsize=25,
    bbox=dict(
        boxstyle="round",
        fc="salmon",
        ec="red",
    ),
    arrowprops=dict(
        arrowstyle="wedge,tail_width=1.",
        fc="salmon",
        ec="red",
        patchA=None,
        connectionstyle="arc3,rad=-0.1",
    ),
)

plt.tight_layout()
plt.savefig(fname="scatter_plot.png")
plt.show()
