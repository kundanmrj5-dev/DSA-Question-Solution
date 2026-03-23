# ============================================================
# Q12. Second Smallest and Second Largest in Array
# Input: [1,2,4,7,7,5]
# Output: Second Smallest: 2, Second Largest: 5
# ============================================================

def second_smallest_largest(arr):
    unique = sorted(set(arr))
    if len(unique) < 2:
        return -1, -1
    return unique[1], unique[-2]

# Tests
test_cases = [
    [1, 2, 4, 7, 7, 5],
    [1],
    [3, 3, 3],
    [10, 20, 30, 40],
]

for arr in test_cases:
    second_small, second_large = second_smallest_largest(arr)
    print(f"Array: {arr}")
    print(f"  Second Smallest : {second_small}")
    print(f"  Second Largest  : {second_large}")
