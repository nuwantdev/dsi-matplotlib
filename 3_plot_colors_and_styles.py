# ======================================================================
# Matplotlib - Plot Colors & Styles
# ======================================================================

import matplotlib.pyplot as plt

x_values = [0,1,2,3,4,5,6,7,8,9]
y_values = [x ** 2 for x in x_values]
z_values = [x ** 3 for x in x_values]

plt.title("I am a Title")
plt.xlabel("X Values")
plt.ylabel('Y Values')

plt.plot(x_values,y_values, label="X Squared", color='deeppink', linewidth=3, linestyle='--', marker='o', markersize=8, markeredgecolor='#000000', markerfacecolor='orange')
plt.plot(x_values,z_values, label="X Cubed", color=[0.75,0.50,0.2], linewidth=2, linestyle=':', marker='x', markersize=10) # '#ff00ef'
plt.grid()
plt.legend()

plt.show()

