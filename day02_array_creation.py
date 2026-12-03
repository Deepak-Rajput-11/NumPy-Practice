import numpy as np

# Array creation using zeros()
# arr = np.zeros(4)
# print(arr)

# arr1 = np.zeros((3, 2))
# print(arr1)


# Array creation using ones()
# arr = np.ones(6)
# print(arr)

# arr1 = np.ones((2, 4))
# print(arr1)


# Array creation using arange()
# arr = np.arange(5, 15)
# print(arr)

# arr1 = np.arange(10, 50, 5)
# print(arr1)


# Array creation using linspace()
# arr = np.linspace(0, 100, 6)
# print(arr)


# Checking array data types
# arr = np.array([10, 20, 30, 40])
# arr1 = np.array([10.5, 20.5, 30.5])

# print(arr.dtype)
# print(arr1.dtype)


# Specifying data type during array creation
# arr = np.array([1, 2, 3, 4, 5], dtype=float)
# print(arr)
# print(arr.dtype)


# Changing data type using astype()
# arr = np.array([1.5, 2.5, 3.5, 4.5])
# new_arr = arr.astype(int)

# print(new_arr)
# print(new_arr.dtype)


# Converting float values to integers
# arr = np.array([10.8, 20.5, 30.9])
# new_arr = arr.astype(int)

# print(new_arr)


# Combined practice
arr = np.linspace(0, 20, 5)
new_arr = arr.astype(int)

print(new_arr)
print(new_arr.dtype)
