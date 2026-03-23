# ============================================================
# Q16. Kth Largest Element in an Array (without sorting)
# Uses Min-Heap of size k (O(n log k))
# ============================================================

import heapq

def find_kth_largest(nums, k):
    # Use a min-heap of size k
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]

# Tests
test_cases = [
    ([3, 2, 1, 5, 6, 4], 2),
    ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4),
    ([1], 1),
]

for nums, k in test_cases:
    result = find_kth_largest(nums, k)
    print(f"nums={nums}, k={k}  =>  {k}th Largest = {result}")
