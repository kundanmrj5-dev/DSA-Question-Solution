# ============================================================
# Q9. Binary Search
# Input: Array [1..9], Target: 4
# Output: 3 (index)
# ============================================================

def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Test
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
target = 4

result = binary_search(arr, target)
print(f"Array: {arr}")
print(f"Target: {target}")
print(f"Output (Index): {result}")

# Additional tests
for t in [1, 9, 5, 10]:
    idx = binary_search(arr, t)
    print(f"binary_search({t}) = {idx}")
