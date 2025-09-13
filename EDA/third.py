# create 3d numpy array of shade 2,3,4 filled with random integers from 0 to 9 print its dimesions and shape size and datatype also slice every alternate element and modify the last element of the array 
#given an array 9,1,5,3,7,2, find the smallest 3 element using the mp partion and find the 1 nearest neigbhours considring 3 poits from the given array
#create structured array for the student with fields name type is string length is a 4 age is integer and type is intger stu pass poplate with 3 record and prith name of the student how score less then 16
#compare dtype specification using list of tuple and dictory,string 
#why partition is faster then full sorting give real world use case 
#explain the diffrent between view and the copy when slicing arrays in numpy 
#why the numpy chose views by default 
import numpy as np
a = np.array([9, 1, 5, 3, 7, 2])

# Partition to get 3 smallest
smallest_3 = np.partition(a, 3)[:3]
print("Smallest 3 elements:", smallest_3)

# 3D array with shape (2, 3, 4), random integers from 0–9
arr = np.random.randint(0, 10, size=(2, 3, 4))

print("Array:\n", arr)
print("Dimensions (ndim):", arr.ndim)
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Datatype:", arr.dtype)

# Slice every alternate element
sliced = arr[:, ::2, ::2]
print("\nSliced every alternate element:\n", sliced)

# Modify last element
arr[-1, -1, -1] = 99
print("\nArray after modifying last element:\n", arr)

points = np.array([9, 1, 5])  # selecting 3 points
target = 7

# Compute distances
distances = np.abs(points - target)
nearest_index = np.argmin(distances)
print("Nearest neighbour of", target, "is", points[nearest_index])