# ============================================================
# Q33. First Non-Repeated Character in a String
# Input: "swiss"  Output: 'w'
# ============================================================

def first_non_repeated(s):
    from collections import Counter
    freq = Counter(s)
    for ch in s:
        if freq[ch] == 1:
            return ch
    return None

# Tests
test_cases = ["swiss", "aabbcc", "abcabc", "programming"]
for s in test_cases:
    result = first_non_repeated(s)
    print(f"Input: \"{s}\"  =>  First Non-Repeated: '{result}'")
