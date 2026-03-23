# ============================================================
# Q25. Intersection of Two Arrays (unique elements only)
# Input: nums1=[1,2,2,1], nums2=[2,2]  Output: [2]
# ============================================================

def intersection(nums1, nums2):
    return list(set(nums1) & set(nums2))

# Tests
test_cases = [
    ([1, 2, 2, 1], [2, 2]),
    ([4, 9, 5], [9, 4, 9, 8, 4]),
    ([1, 2, 3], [4, 5, 6]),
]

for nums1, nums2 in test_cases:
    result = intersection(nums1, nums2)
    print(f"nums1={nums1}, nums2={nums2}")
    print(f"Intersection = {result}")
