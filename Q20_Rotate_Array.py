# ============================================================
# Q20. Rotate Array to the Right by k Steps
# Input: nums=[1,2,3,4,5,6,7], k=3
# Output: [5,6,7,1,2,3,4]
# ============================================================

def rotate(nums, k):
    n = len(nums)
    k = k % n  # Handle k > n
    nums[:] = nums[-k:] + nums[:-k]

# Tests
test_cases = [
    ([1, 2, 3, 4, 5, 6, 7], 3),
    ([-1, -100, 3, 99], 2),
    ([1, 2], 3),
]

for nums, k in test_cases:
    original = nums.copy()
    rotate(nums, k)
    print(f"Input: {original}, k={k}")
    print(f"Output: {nums}")
