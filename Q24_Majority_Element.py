# ============================================================
# Q24. Majority Element (Boyer-Moore Voting Algorithm)
# Element appearing more than n/2 times
# Input: [3,2,3]  Output: 3
# ============================================================

def majority_element(nums):
    candidate, count = None, 0
    for num in nums:
        if count == 0:
            candidate = num
        count += (1 if num == candidate else -1)
    return candidate

# Tests
test_cases = [
    [3, 2, 3],            # Expected: 3
    [2, 2, 1, 1, 1, 2, 2],  # Expected: 2
    [1],                  # Expected: 1
    [6, 5, 5],            # Expected: 5
]

for nums in test_cases:
    print(f"nums={nums}  =>  Majority Element = {majority_element(nums)}")
