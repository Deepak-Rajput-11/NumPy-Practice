import numpy as np

# Positive Indexing
# Accessing elements using their positive positions (starting from 0).
# arr = np.array([5, 15, 25, 35, 45, 55])
# print(arr[0])
# print(arr[2])
# print(arr[5])


# Negative Indexing
# Accessing elements from the end of an array (starting from -1).
# print(arr[-1])
# print(arr[-2])
# print(arr[-4])


# Array Slicing
# Extracting a portion of an array using start and stop indexes.
# Stop index is excluded.
# arr = np.array([10, 20, 30, 40, 50, 60])
# print(arr[1:4])
# print(arr[0:3])
# print(arr[3:6])


# Slicing with Step
# The step determines how many positions to skip between elements.
# print(arr[0:5:2])
# print(arr[0:5:3])
# print(arr[5::-1])


# 2D Array Indexing
# Accessing elements using row and column indexes.
# arr = np.array([[5, 10, 15], [20, 25, 30], [35, 40, 45]])
# print(arr[0, 0])
# print(arr[1, 2])
# print(arr[2, 1])


# 2D Array Slicing
# Selecting specific rows and columns from a 2D array.
# arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
# print(arr[0:1, 0:3])
# print(arr[0:3, 1:2])
# print(arr[0:2, 1:3])


# Reshaping Arrays
# reshape() changes the dimensions of an array without changing its elements.
# The total number of elements must remain the same.
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
# new_arr = arr.reshape(3, 4)
# new_arr2 = arr.reshape(4, 3)
# print(new_arr)
# print(new_arr2)


# Flattening Arrays
# flatten() converts a multidimensional array into a 1D array.
# It returns a copy, so changes to the flattened array do not affect the original.
arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

new_arr = arr.flatten()
print(new_arr)
