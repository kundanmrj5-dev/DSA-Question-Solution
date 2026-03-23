# ============================================================
# Q38. Longest Substring Without Repeating Characters (Sliding Window)
# Input: "abcabcbb"  Output: 3
# Input: "bbbbb"     Output: 1
# Input: "pwwkew"    Output: 3
# ============================================================

def length_of_longest_substring(s):
    char_index = {}
    max_len = 0
    left = 0

    for right, ch in enumerate(s):
        if ch in char_index and char_index[ch] >= left:
            left = char_index[ch] + 1
        char_index[ch] = right
        max_len = max(max_len, right - left + 1)

    return max_len

# Tests
test_cases = ["abcabcbb", "bbbbb", "pwwkew", "", "au", "dvdf"]
for s in test_cases:
    print(f"Input: \"{s}\"  =>  Longest Substring Length: {length_of_longest_substring(s)}")
