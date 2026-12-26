import numpy as np
#question 1
arr1=np.array([1,2,3,4,8],dtype=np.int8)
print(arr1.dtype)

#question 2
arr2=np.array([100,200,300,400],dtype=np.int32)
print(arr2, arr2.dtype)

#question 3
arr3=np.array([2,45,69,87,33],dtype=np.int64)
print(arr3, arr3.dtype)

#question 4
arr4=np.array([255],dtype=np.uint8)
print(arr4, arr4.dtype)

#question 5
arr5=np.array([5,4,6,8,9],dtype=np.float32)
arr51=np.array([5,4,6,8,9],dtype=np.float64)
print(arr5, arr5.dtype)
print(arr51, arr51.dtype)

#question 6
arr6=np.array([True,False,True,True,False],dtype=np.bool_)
print(arr6, arr6.dtype)

#question 7
arr7=np.array([3+4j,5+6j,8j],dtype=np.complex64)
print(arr7, arr7.dtype)

#question 8
arr8=np.array(["Python","Numpy","Pandas"],dtype=np.str_)
print(arr8, arr8.dtype)