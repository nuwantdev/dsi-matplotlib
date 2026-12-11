# ======================================================================
# Matplotlib - First Plot
# ======================================================================

import pandas as pd
import matplotlib.pyplot as plt

x_values = [0,1,2,3,4,5,6,7,8,9]
x_squared = [ x ** 2 for x in x_values]

plt.plot(x_values,x_squared)
plt.title('Exponential Growth between x and x^2')
plt.xlabel('The value of x')
plt.ylabel('The value of y')
plt.show()

df = pd.DataFrame({
    "X":x_values,
    "Y":x_squared
})
plt.plot(df['X'],df['Y'])
plt.title('Exponential Growth between x and x^2')
plt.xlabel('The value of x')
plt.ylabel('The value of y')
plt.show()







