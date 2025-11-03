import numpy as np

# =========================================================
# Q1: Questions on Basic NumPy Array
# =========================================================

# (a) Reverse the NumPy array
arr = np.array([1, 2, 3, 6, 4, 5])
reversed_arr = arr[::-1]
print("Q1(a) Reversed Array:", reversed_arr)

# (b) Flatten the NumPy array using two methods
array1 = np.array([[1, 2, 3], [2, 4, 5], [1, 2, 3]])
flat1 = array1.flatten()
flat2 = array1.ravel()
print("\nQ1(b) Flattened Arrays:")
print("Method 1 (flatten):", flat1)
print("Method 2 (ravel):", flat2)

# (c) Compare two numpy arrays
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[1, 2], [3, 4]])
comparison = np.array_equal(arr1, arr2)
print("\nQ1(c) Arrays Equal?:", comparison)

# (d) Most frequent value and indices
x = np.array([1, 2, 3, 4, 5, 1, 2, 1, 1])
vals, counts = np.unique(x, return_counts=True)
max_freq_val = vals[np.argmax(counts)]
indices = np.where(x == max_freq_val)
print("\nQ1(d) Most Frequent Value:", max_freq_val)
print("Indices:", indices[0])

y = np.array([1, 1, 1, 2, 3, 4, 2, 4, 3, 3])
vals2, counts2 = np.unique(y, return_counts=True)
max_freq_val2 = vals2[np.argmax(counts2)]
indices2 = np.where(y == max_freq_val2)
print("Most Frequent in y:", max_freq_val2)
print("Indices:", indices2[0])

# (e) Matrix operations
gfg = np.matrix('4 1 9; 12 3 1; 4 5 6')
print("\nQ1(e) Matrix gfg:\n", gfg)
print("Sum of all elements:", gfg.sum())
print("Sum row-wise:", np.sum(gfg, axis=1))
print("Sum column-wise:", np.sum(gfg, axis=0))

# (f) For matrix n_array
n_array = np.array([[55, 25, 15], [30, 44, 2], [11, 45, 77]])
diag_sum = np.trace(n_array)
eig_vals, eig_vecs = np.linalg.eig(n_array)
inv_matrix = np.linalg.inv(n_array)
det_matrix = np.linalg.det(n_array)
print("\nQ1(f) Matrix n_array:\n", n_array)
print("Sum of diagonal elements:", diag_sum)
print("Eigenvalues:", eig_vals)
print("Eigenvectors:\n", eig_vecs)
print("Inverse:\n", inv_matrix)
print("Determinant:", det_matrix)

# (g) Matrix multiplication and covariance
p = np.array([[1, 2], [2, 3]])
q = np.array([[4, 5], [6, 7]])
mul1 = np.dot(p, q)
cov1 = np.cov(p, q)
print("\nQ1(g)(i) Multiplication:\n", mul1)
print("Covariance:\n", cov1)

p2 = np.array([[1, 2], [2, 3], [4, 5]])
q2 = np.array([[4, 5, 1], [6, 7, 2]])
mul2 = np.dot(p2, q2)
cov2 = np.cov(p2.T, q2.T)
print("\nQ1(g)(ii) Multiplication:\n", mul2)
print("Covariance:\n", cov2)

# (h) Inner, Outer, Cartesian products
x = np.array([[2, 3, 4], [3, 2, 9]])
y = np.array([[1, 5, 0], [5, 10, 3]])
inner = np.inner(x, y)
outer = np.outer(x, y)
cartesian = np.array(np.meshgrid(x.flatten(), y.flatten())).T.reshape(-1, 2)
print("\nQ1(h) Inner Product:\n", inner)
print("Outer Product:\n", outer)
print("Cartesian Product:\n", cartesian)

# =========================================================
# Q2: Based on NumPy Mathematics and Statistics
# =========================================================

array = np.array([[1, -2, 3], [-4, 5, -6]])

# (a)(i) Element-wise absolute
abs_val = np.abs(array)
print("\nQ2(a)(i) Absolute Values:\n", abs_val)

# (a)(ii) Percentiles
flat = array.flatten()
p25, p50, p75 = np.percentile(flat, [25, 50, 75])
print("\nQ2(a)(ii) Percentiles (Flattened Array): 25th =", p25, ", 50th =", p50, ", 75th =", p75)

# (a)(iii) Mean, Median, Std Dev
mean_flat = np.mean(flat)
median_flat = np.median(flat)
std_flat = np.std(flat)
print("\nQ2(a)(iii) Statistics (Flattened): Mean =", mean_flat, ", Median =", median_flat, ", Std Dev =", std_flat)
print("Per Column Mean:", np.mean(array, axis=0))
print("Per Row Mean:", np.mean(array, axis=1))

# (b) Floor, Ceil, Truncate, Round
a = np.array([-1.8, -1.6, -0.5, 0.5, 1.6, 1.8, 3.0])
floor_vals = np.floor(a)
ceil_vals = np.ceil(a)
trunc_vals = np.trunc(a)
round_vals = np.round(a)
print("\nQ2(b) Floor:", floor_vals)
print("Ceiling:", ceil_vals)
print("Truncated:", trunc_vals)
print("Rounded:", round_vals)






import numpy as np

# =========================================================
# Q3(a) Sorting Operations
# =========================================================

array = np.array([10, 52, 62, 16, 16, 54, 453])

# (i) Sorted array
sorted_arr = np.sort(array)
print("Q3(a)(i) Sorted Array:", sorted_arr)

# (ii) Indices of sorted array
sorted_indices = np.argsort(array)
print("Q3(a)(ii) Indices of Sorted Array:", sorted_indices)

# (iii) 4 smallest elements
smallest4 = np.sort(array)[:4]
print("Q3(a)(iii) 4 Smallest Elements:", smallest4)

# (iv) 5 largest elements
largest5 = np.sort(array)[-5:]
print("Q3(a)(iv) 5 Largest Elements:", largest5)

# =========================================================
# Q3(b) Searching / Filtering Operations
# =========================================================

array2 = np.array([1.0, 1.2, 2.2, 2.0, 3.0, 2.0])

# (i) Integer elements only
integer_elements = array2[np.floor(array2) == array2]
print("\nQ3(b)(i) Integer Elements Only:", integer_elements)

# (ii) Float elements only
float_elements = array2[np.floor(array2) != array2]
print("Q3(b)(ii) Float Elements Only:", float_elements)





import numpy as np
import cv2

# =========================================================
# Q4(a) Function: Read image and save array as text
# =========================================================

def img_to_array(path):
    img = cv2.imread(path)

    if img is None:
        print("❌ Error: Image not found at path:", path)
        return
    
    # Check color or grayscale
    if len(img.shape) == 3:  # RGB image
        print("RGB Image Detected!")
        np.savetxt("rgb_image_array.txt", img.reshape(-1, 3), fmt="%d")
    else:  # Grayscale image
        print("Grayscale Image Detected!")
        np.savetxt("gray_image_array.txt", img, fmt="%d")

    print("✅ Image array saved successfully!")

# Example:
# img_to_array("sample.jpg")

# =========================================================
# Q4(b) Load the saved file into Jupyter Notebook
# =========================================================

def load_array_from_txt(file_path):
    arr = np.loadtxt(file_path)
    print("✅ Loaded Array Shape:", arr.shape)
    return arr

# Example:
# loaded_arr = load_array_from_txt("rgb_image_array.txt")
# print(loaded_arr)
