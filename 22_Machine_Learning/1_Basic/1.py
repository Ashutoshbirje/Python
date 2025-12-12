import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]

# Mean Mode Median
print("The mean of data is :", np.mean(speed))
print("The meadian of data is :", np.median(speed))
print("The mean of data is :", stats.mode(speed))

data1 = [86,87,88,86,87,85,86]
data2 = [32,111,138,28,59,77,97]

# SD and variance
print("The SD of data1 is :", np.std(data1))
print("The Variance of data1 is :", np.var(data1))
print("The SD of data2 is :", np.std(data2))
print("The Variance of data2 is :", np.var(data2))

ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]

# Percentile
print("The 75 percentile of ages is :", np.percentile(ages, 75))

# Data Distribution
# np.random.uniform(START,END,Number_Of_Data_Point)
x = np.random.uniform(0.0,5.0,250)
print(x)

# histogram
plt.hist(x, 5)
plt.show()

# Normal Data Distribution
# np.random.normal(MEAN, SD, Number_Of_Data_Point)
y = np.random.normal(5.0, 1.0, 100000)

# histogram
# plt.hist(y, 100)
# plt.show()

# Data set
a = [5,7,8,7,2,17,2,9,4,11,12,9,6]
b = [99,86,87,88,111,86,103,87,94,78,77,85,86]

# Scatter Plot
# plt.scatter(a, b)
# plt.show()

# Random Data Distribution
c = np.random.normal(5.0, 1.0, 1000)
d = np.random.normal(10.0, 2.0, 1000)

# Scatter Plot
# plt.scatter(c, d)
# plt.show()