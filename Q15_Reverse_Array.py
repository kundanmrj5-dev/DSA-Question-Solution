# ============================================================
# Q15. Reverse an Array
# Input: {5,4,3,2,1}  Output: {1,2,3,4,5}
# ============================================================

def reverse_array(arr):
    return arr[::-1]

# Alternative in-place approach
def reverse_array_inplace(arr):
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr

# Tests
test_cases = [
    [5, 4, 3, 2, 1],
    [10, 20, 30, 40],
    [1],
    [],
]

for arr in test_cases:
    print(f"Input:  {arr}")
    print(f"Output: {reverse_array(arr)}")
