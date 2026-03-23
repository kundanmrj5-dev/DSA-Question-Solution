# ============================================================
# Q31. Check Valid Anagram
# Input: s="anagram", t="nagaram"  Output: true
# Input: s="rat", t="car"          Output: false
# ============================================================

def is_anagram(s, t):
    if len(s) != len(t):
        return False
    from collections import Counter
    return Counter(s) == Counter(t)

# Tests
test_cases = [
    ("anagram", "nagaram"),  # True
    ("rat", "car"),          # False
    ("listen", "silent"),    # True
    ("hello", "world"),      # False
]

for s, t in test_cases:
    print(f"s=\"{s}\", t=\"{t}\"  =>  isAnagram: {is_anagram(s, t)}")
