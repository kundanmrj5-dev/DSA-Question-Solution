# ============================================================
# Q13. Merge Intervals
# Input: [[1,3],[2,6],[8,10],[15,18]]
# Output: [[1,6],[8,10],[15,18]]
# ============================================================

def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

# Test
intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
print(f"Input Intervals: {intervals}")
result = merge_intervals(intervals)
print(f"Merged Intervals: {result}")

# Additional test
intervals2 = [[1, 4], [4, 5]]
print(f"\nInput Intervals: {intervals2}")
print(f"Merged Intervals: {merge_intervals(intervals2)}")
