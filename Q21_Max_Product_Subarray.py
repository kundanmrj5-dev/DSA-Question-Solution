# ============================================================
# Q21. Maximum Product Subarray
# Input: nums=[2,3,-2,4]  Output: 6
# Input: nums=[-2,0,-1]   Output: 0
# ============================================================

def max_product(nums):
    max_prod = nums[0]
    min_prod = nums[0]
    result   = nums[0]

    for num in nums[1:]:
        candidates = (num, max_prod * num, min_prod * num)
        max_prod = max(candidates)
        min_prod = min(candidates)
        result = max(result, max_prod)

    return result

# Tests
test_cases = [
    [2, 3, -2, 4],    # Expected: 6
    [-2, 0, -1],      # Expected: 0
    [-2, 3, -4],      # Expected: 24
    [0, 2],           # Expected: 2
]

for nums in test_cases:
    print(f"nums={nums}  =>  Max Product Subarray = {max_product(nums)}")
