# ============================================================
# Q10. Count Occurrences of Each Integer in Array
# Input: [1,2,3,3,4,1,4,5,1,2]
# Output: each element with its count
# ============================================================

def count_occurrences(arr):
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
    return freq

# Test
arr = [1, 2, 3, 3, 4, 1, 4, 5, 1, 2]
print(f"Array: {arr}")
freq = count_occurrences(arr)

for num in sorted(freq):
    print(f"{num} occurs {freq[num]} times")
