import numpy as np

# Scalar Arithmetic Operations
# Applying arithmetic operations between an array and a single value.
# arr = np.array([5, 10, 15, 20, 25])
# print(arr + 10)
# print(arr - 5)
# print(arr * 3)
# print(arr / 5)


# Element-wise Arithmetic Operations
# Performing arithmetic operations between corresponding elements of two arrays.
# arr1 = np.array([5, 10, 15, 20])
# arr2 = np.array([2, 4, 6, 8])
# print(arr1 + arr2)
# print(arr1 - arr2)
# print(arr1 * arr2)
# print(arr1 / arr2)


# Aggregate Functions
# Calculating the sum, minimum and maximum values of an array.
# arr = np.array([12, 25, 8, 40, 15, 30])
# print(np.sum(arr))
# print(np.min(arr))
# print(np.max(arr))


# Statistical Functions
# Calculating the mean, median and standard deviation of an array.
# arr = np.array([5, 10, 15, 20, 25])
# print(np.mean(arr))
# print(np.median(arr))
# print(np.std(arr))


# Mathematical Functions
# Applying mathematical operations to each element of an array.
# sqrt() calculates square roots.
# square() squares each element.
# exp() calculates e raised to the power of each element.
# arr = np.array([5, 10, 15, 20, 25])
# print(np.sqrt(arr))
# print(np.square(arr))
# print(np.exp(arr))


# Axis-based Operations
# axis=0 performs operations column-wise.
# axis=1 performs operations row-wise.
# arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
# print(np.sum(arr, axis=0))
# print(np.sum(arr, axis=1))


# Combined Practice
# Calculating column sums, row sums, column means and row maximums.
arr = np.array([[5, 10, 15], [20, 25, 30], [35, 40, 45]])

print(np.sum(arr, axis=0))
print(np.sum(arr, axis=1))
print(np.mean(arr, axis=0))
print(np.max(arr, axis=1))
