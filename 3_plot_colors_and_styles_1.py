# ======================================================================
# Matplotlib - Plot Colors & Styles
# Official Ref: https://matplotlib.org/stable/gallery/color/named_colors.html
# ======================================================================

import matplotlib.pyplot as plt

x_values = [0,1,2,3,4,5,6,7,8,9]
y_values = [x ** 2 for x in x_values]
z_values = [x ** 3 for x in x_values]

print('Avilable Styles')
print(plt.style.available)
plt.style.use('seaborn-v0_8-darkgrid')

plt.title("Exponential Growth")
plt.xlabel("X Values")
plt.ylabel('Y Values')

plt.plot(x_values,y_values, label="X Squared", marker='o')
plt.plot(x_values,z_values, label="X Cubed", marker='*')
#plt.grid()
plt.legend()

plt.show()

