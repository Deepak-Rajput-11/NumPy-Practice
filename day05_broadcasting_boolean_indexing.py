import numpy as np

# Broadcasting with 2D and 1D Arrays
# NumPy automatically expands compatible dimensions to perform operations.
# arr1 = np.array([[2, 4, 6], [8, 10, 12]])
# arr2 = np.array([10, 20, 30])
# print(arr1 + arr2)


# Broadcasting with Different Dimensions
# NumPy broadcasts arrays with compatible shapes during operations.
# arr1 = np.array([[10], [20], [30]])
# arr2 = np.array([1, 2, 3])
# print(arr1 + arr2)


# Boolean Indexing
# Selecting array elements that satisfy a given condition.
# arr = np.array([10, 15, 20, 25, 30, 35])
# print(arr[arr < 25])


# Combining Boolean Conditions
# & (AND) selects elements satisfying both conditions.
# | (OR) selects elements satisfying at least one condition.
# Each condition must be enclosed in parentheses.
# arr = np.array([10, 15, 20, 25, 30, 35, 40])
# print(arr[(arr < 15) | (arr > 30)])


# Boolean Indexing with 2D Arrays
# Extracting matching elements from a multidimensional array.
# The selected elements are returned as a 1D array.
# arr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
# print(arr[arr <= 40])


# Combined Practice
# Filtering elements using conditions and calculating their sum.
arr = np.array([[12, 25, 38], [45, 18, 60], [32, 55, 10]])

print(arr[arr > 30])
print(arr[(arr >= 15) & (arr <= 50)])

# Extracting elements greater than 30 and calculating their sum.
arr1 = arr[arr > 30]
print(np.sum(arr1))
