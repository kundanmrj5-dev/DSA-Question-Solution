# ============================================================
# Q32. First Unique Character in a String (return index)
# Input: "leetcode"     Output: 0
# Input: "loveleetcode" Output: 2
# Input: "aabb"         Output: -1
# ============================================================

def first_uniq_char(s):
    from collections import Counter
    freq = Counter(s)
    for i, ch in enumerate(s):
        if freq[ch] == 1:
            return i
    return -1

# Tests
test_cases = ["leetcode", "loveleetcode", "aabb", "z", "aabbc"]
for s in test_cases:
    idx = first_uniq_char(s)
    ch = s[idx] if idx != -1 else "None"
    print(f"s=\"{s}\"  =>  Index: {idx}  (char: '{ch}')")
