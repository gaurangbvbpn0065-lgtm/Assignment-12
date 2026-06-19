import numpy as np

# ==========================================
# 1. Create NumPy Array
# ==========================================

arr = np.array([1, 2, 3, 4, 5, 6])
print("Original 1D Array:")
print(arr)

# Convert 1D array to 2D
arr2d = arr.reshape(2, 3)
print("\n1D to 2D Array:")
print(arr2d)

# Print Array Attributes
print("\nArray Attributes")
print("Shape:", arr2d.shape)
print("Dimension:", arr2d.ndim)
print("Data Type:", arr2d.dtype)
print("Item Size:", arr2d.itemsize)

# ==========================================
# Create 3x3 Array of all 9
# ==========================================

array9 = np.full((3, 3), 9)
print("\n3x3 Array of 9:")
print(array9)

# ==========================================
# 10 Evenly Spaced Values between 25 and 125
# ==========================================

even_space = np.linspace(25, 125, 10)
print("\nEvenly Spaced Values:")
print(even_space)

# ==========================================
# Convert Python List into NumPy Array
# ==========================================

lst = [10, 20, 30, 40]
numpy_arr = np.array(lst)
print("\nList to NumPy Array:")
print(numpy_arr)

# ==========================================
# Reverse 1D NumPy Array
# ==========================================

reverse = numpy_arr[::-1]
print("\nReversed Array:")
print(reverse)

# ==========================================
# Create 4x4x3 Array and Extract Element
# ==========================================

arr3d = np.arange(48).reshape(4, 4, 3)

print("\n4x4x3 Array:")
print(arr3d)

print("\nSecond Set, First Row, Last Column:")
print(arr3d[1, 0, -1])

# ==========================================
# Extract Odd Rows and Even Columns
# ==========================================

matrix = np.arange(1, 17).reshape(4, 4)

print("\n4x4 Matrix:")
print(matrix)

print("\nOdd Rows and Even Columns:")
print(matrix[::2, 1::2])

# ==========================================
# Slice First Two Rows and First Two Columns
# of Second Set from 4x4x3 Array
# ==========================================

print("\nSlice from Second Set:")
print(arr3d[1, :2, :2])

# ==========================================
# Replace Odd Numbers with -1 using Loop
# ==========================================

arr_replace = np.array([[23, 56, 78, 93],
                        [71, 82, 13, 24]])

for i in range(arr_replace.shape[0]):
    for j in range(arr_replace.shape[1]):
        if arr_replace[i][j] % 2 != 0:
            arr_replace[i][j] = -1

print("\nReplace Odd Numbers with -1:")
print(arr_replace)

# ==========================================
# Get Indices of Non-Zero Elements
# ==========================================

arr_nonzero = np.array([1, 0, 2, 0, 3, 0, 4])

print("\nIndices of Non-Zero Elements:")
print(np.nonzero(arr_nonzero))

# ==========================================
# Arithmetic Operations
# ==========================================

a = np.array([10, 20, 30])
b = np.array([5, 4, 3])

print("\nAddition:")
print(a + b)

print("\nMultiplication:")
print(a * b)

# ==========================================
# Dot Product
# ==========================================

arr1 = np.array([15, 20, 25])
arr2 = np.array([10, 40, 37])

dot_product = np.dot(arr1, arr2)

print("\nDot Product:")
print(dot_product)