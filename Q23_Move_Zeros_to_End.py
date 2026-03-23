# ============================================================
# Q23. Move Zeros to End (in-place, preserve relative order)
# Input: [0,1,0,3,12]  Output: [1,3,12,0,0]
# ============================================================

def move_zeroes(nums):
    pos = 0  # Position to place next non-zero element
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[pos] = nums[i]
            pos += 1
    # Fill remaining positions with zeros
    for i in range(pos, len(nums)):
        nums[i] = 0

# Tests
test_cases = [
    [0, 1, 0, 3, 12],
    [0],
    [1, 0, 0, 2, 3],
    [0, 0, 0, 1],
]

for nums in test_cases:
    original = nums.copy()
    move_zeroes(nums)
    print(f"Input: {original}  =>  Output: {nums}")
