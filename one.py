import numpy as np 

# arr = np.array([1,2,3,6,4,5])
# print(np.flip(arr))

# arr1 = np.array([[1, 2, 3], [2, 4, 5], [1, 2, 3]])
# print(arr1.flatten())

# arr1 = np.array([[1, 2], [3, 4]])
# arr2 = np.array([[1, 2], [3, 4]])
# if np.array_equal(arr1 , arr2):
#     print("ARRAY ARE EQUAL")

# x = np.array([1, 2, 3, 4, 5, 1, 2, 1, 1])
# val , count = np.unique(x , return_counts=True)
# print(val , count)

# gfg = np.matrix('[4,1,9 ; 12 , 3 ,1;4,5,6]')
# print(gfg)

# print(gfg.sum())
# print(gfg.sum(axis=0))
# print(gfg.sum(axis=1))

# arr = np.array([[55, 25, 15], [30, 44, 2], [11, 45, 77]])
# print(np.trace(arr))
# eig_val , eig_vec = np.linalg.eig(arr)
# print("eig_val:" ,eig_val)
# print("eig_vec :" ,eig_vec)
# print(np.linalg.det(arr))
# print(np.linalg.inv(arr))

# arr = np.array([[55, 25, 15], [30, 44, 2], [11, 45, 77]])
# for i in range(0 , arr.shape[0]):
#     for j in range(0 , arr.shape[1]):
#         print(arr[i][j] , end=' ')
#     print(" ")

# x = np.array([1, 2, 3, 4, 5, 1, 2, 1, 1])
# y = np.unique(x , return_counts=True)
# print(y[0][0])


# for i in range(0 , x.size):
#     if x[i] == y[0][0]:
#         print(i , end=' ')

# p = [[1,2],[2,3]]
# q = [[4,5],[6,7]]

# print(np.dot(p , q))
# print(np.cov(p,q))

# x = np.array([[2,3,4], [3,2,9]])
# y = np.array([[4,5,1], [6,7,2]])

# x1 = x.flatten()
# y1 = y.flatten()

# ans = np.empty((0, 2), int)   # start with empty 2-column array

# for i in range(x1.size):
#     for j in range(y1.size):
#         ans = np.append(ans, [[x1[i], y1[j]]], axis=0)

# print(ans)


# print(np.inner(x,y))
# print(np.outer(x,y))

x = np.array([[1, -2, 3],[-4, 5, -6]])

x1 = x.flatten()
print(x1)

for i in x1:
    print(abs(i) , end = ' ')