# ============================================================
# Q17. Missing Number in Range [0, n]
# Uses XOR trick for O(n) time, O(1) space
# ============================================================

def missing_number(nums):
    n = len(nums)
    # Sum formula: sum of 0..n = n*(n+1)//2
    expected = n * (n + 1) // 2
    return expected - sum(nums)

# Alternative XOR approach
def missing_number_xor(nums):
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num
    return result

# Tests
test_cases = [
    [3, 0, 1],       # Expected: 2
    [0, 1],          # Expected: 2
    [9, 6, 4, 2, 3, 5, 7, 0, 1],  # Expected: 8
]

for nums in test_cases:
    print(f"Input: {nums}")
    print(f"Missing Number: {missing_number(nums)}")
