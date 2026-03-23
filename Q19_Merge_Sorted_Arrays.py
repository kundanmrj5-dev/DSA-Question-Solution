# ============================================================
# Q19. Merge Two Sorted Arrays (in-place into nums1)
# Input: nums1=[1,2,3,0,0,0], m=3, nums2=[2,5,6], n=3
# Output: [1,2,2,3,5,6]
# ============================================================

def merge(nums1, m, nums2, n):
    # Start merging from the end
    p1, p2, p = m - 1, n - 1, m + n - 1
    while p1 >= 0 and p2 >= 0:
        if nums1[p1] >= nums2[p2]:
            nums1[p] = nums1[p1]
            p1 -= 1
        else:
            nums1[p] = nums2[p2]
            p2 -= 1
        p -= 1
    # Copy remaining nums2 elements
    while p2 >= 0:
        nums1[p] = nums2[p2]
        p2 -= 1
        p -= 1

# Tests
test_cases = [
    ([1,2,3,0,0,0], 3, [2,5,6], 3),
    ([1], 1, [], 0),
    ([0], 0, [1], 1),
]

for nums1, m, nums2, n in test_cases:
    print(f"nums1={nums1[:m]}, nums2={nums2}")
    merge(nums1, m, nums2, n)
    print(f"Merged: {nums1}")
