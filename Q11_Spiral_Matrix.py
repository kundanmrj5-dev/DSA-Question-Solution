# ============================================================
# Q11. Spiral Matrix Traversal
# Input: 5x4 matrix
# Output: elements in spiral order
# ============================================================

def spiral_order(matrix):
    result = []
    if not matrix:
        return result

    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        for col in range(left, right + 1):
            result.append(matrix[top][col])
        top += 1

        for row in range(top, bottom + 1):
            result.append(matrix[row][right])
        right -= 1

        if top <= bottom:
            for col in range(right, left - 1, -1):
                result.append(matrix[bottom][col])
            bottom -= 1

        if left <= right:
            for row in range(bottom, top - 1, -1):
                result.append(matrix[row][left])
            left += 1

    return result

# Test
matrix = [
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9,  10, 11, 12],
    [13, 14, 15, 16],
    [17, 18, 19, 20],
]

print("Matrix (5x4):")
for row in matrix:
    print(row)

result = spiral_order(matrix)
print("\nSpiral Order:")
print(" ".join(map(str, result)))
