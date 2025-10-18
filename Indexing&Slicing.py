# Array Indexing and Slicing (multiple formulae)
import numpy as np
arr=np.array([[1,2,3,4,5,6,7],[3,6,3,7,8,1,8],[4,8,9,5,1,0,2]])
print(arr[0])   # For first element OR first array(column)
print(arr[-1])   # For last element OR last array(column)
print(arr[1:5])   # For slicing of element betwwen the given range OR slicing of arrays
print(arr[:0])     # For first column   #
print(arr[0:])      # For first row      #