# ======================================================================
# Matplotlib - Subplots
# ======================================================================

import matplotlib.pyplot as plt

x_values = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
y_values = [x**2 for x in x_values]
z_values = [x**3 for x in x_values]

# Here subolot (2,1,1) means 2 rows 1 column and plot 1
# Likewise you can create (2,2,1), (2,2,2), (2,2,3) and (2,2,4) for four subplots

plt.subplot(2, 1, 1)
plt.title("X Squared Experiment")
plt.xlabel("X")
plt.ylabel("X Squared")
plt.plot(x_values, y_values, label="X Squared")

# Here subolot (2,1,2) means 2 rows 1 column and plot 2
plt.subplot(2, 1, 2)
plt.bar(x_values, z_values, label="X Cubed", color="orange")
plt.title("X Cubed Experiment")
plt.xlabel("X")
plt.ylabel("X Cubed")

plt.tight_layout()
plt.show()
