import numpy as np
print(np.__version__)

# declaration of array

arr = np.array([1,2,3])
print(arr)
print(type(arr))

# Dimension of array 

a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)

# array indexing
print(arr[0])
