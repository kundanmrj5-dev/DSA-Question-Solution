# ============================================================
# Q18. Find Duplicate Number (Floyd's Cycle Detection)
# Array of N+1 size, elements between 1 and N, one duplicate
# ============================================================

def find_duplicate(arr):
    # Floyd's tortoise and hare
    slow = fast = arr[0]
    while True:
        slow = arr[slow]
        fast = arr[arr[fast]]
        if slow == fast:
            break
    slow = arr[0]
    while slow != fast:
        slow = arr[slow]
        fast = arr[fast]
    return slow

# Tests
test_cases = [
    [1, 3, 4, 2, 2],  # Expected: 2
    [3, 1, 3, 4, 2],  # Expected: 3
]

for arr in test_cases:
    print(f"Input: {arr}")
    print(f"Duplicate: {find_duplicate(arr)}")
