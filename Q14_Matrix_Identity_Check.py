# ============================================================
# Q14. Matrix Identity Check (Check if two matrices are identical)
# ============================================================

def are_matrices_identical(A, B):
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    for i in range(len(A)):
        for j in range(len(A[0])):
            if A[i][j] != B[i][j]:
                return False
    return True

# Test
A = [[1,1,1,1],
     [2,2,2,2],
     [3,3,3,3],
     [4,4,4,4]]

B = [[1,1,1,1],
     [2,2,2,2],
     [3,3,3,3],
     [4,4,4,4]]

C = [[1,1,1,1],
     [2,2,2,2],
     [3,3,3,3],
     [4,4,4,5]]  # Different last element

print("Matrix A:", A)
print("Matrix B:", B)
if are_matrices_identical(A, B):
    print("Output: Matrices are identical")
else:
    print("Output: Matrices are not identical")

print("\nMatrix A:", A)
print("Matrix C:", C)
if are_matrices_identical(A, C):
    print("Output: Matrices are identical")
else:
    print("Output: Matrices are not identical")
