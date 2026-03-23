# ============================================================
# Q8. Matrix Rotation by 90 Degrees Clockwise
# Input:  [[1,2,3],[4,5,6],[7,8,9]]
# Output: [[7,4,1],[8,5,2],[9,6,3]]
# ============================================================

def rotate_90_clockwise(matrix):
    n = len(matrix)
    m = len(matrix[0])
    # Transpose then reverse each row
    rotated = [[matrix[n - 1 - j][i] for j in range(n)] for i in range(m)]
    return rotated

def print_matrix(matrix):
    for row in matrix:
        print(row)

# Test
matrix = [[1, 2, 3],
           [4, 5, 6],
           [7, 8, 9]]

print("Original Matrix:")
print_matrix(matrix)

rotated = rotate_90_clockwise(matrix)
print("\nRotated Matrix (90° Clockwise):")
print_matrix(rotated)
