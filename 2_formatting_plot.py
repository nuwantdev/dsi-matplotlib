# ======================================================================
# Matplotlib - Additional Plot Features
# ======================================================================

import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({"X": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]})


def cubed(x: int) -> int:
    return x**3


df["Y"] = df["X"].apply(lambda x: x**2)
df["Z"] = df["X"].apply(lambda x: cubed(x))

print(df)

# PLOTING THE VALUES
plt.title("Squared and Cubed Figures of x")
plt.plot(df["X"], df["Y"], label="Squared Values")
plt.plot(df["X"], df["Z"], label="Cubed Values")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.legend()

plt.xlim(xmin=0, xmax=15)
plt.ylim(ymin=0, ymax=1000)

# Draw a grid
plt.grid(visible=True)


# How to hide the x and y labels
# Use ticks
plt.xticks([])


plt.show()
