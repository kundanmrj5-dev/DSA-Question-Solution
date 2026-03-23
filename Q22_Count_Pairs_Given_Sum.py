# ============================================================
# Q22. Count Pairs with Given Sum
# Input: arr=[1,5,7,-1,5], target=6  Output: 3
# ============================================================

def count_pairs_with_sum(arr, target):
    freq = {}
    count = 0
    for num in arr:
        complement = target - num
        if complement in freq:
            count += freq[complement]
        freq[num] = freq.get(num, 0) + 1
    return count

# Tests
test_cases = [
    ([1, 5, 7, -1, 5], 6),    # Expected: 3
    ([1, 1, 1, 1], 2),         # Expected: 6
    ([10, 12, 10, 15, -1], 125), # Expected: 0
]

for arr, target in test_cases:
    print(f"arr={arr}, target={target}")
    print(f"Count of pairs = {count_pairs_with_sum(arr, target)}")
