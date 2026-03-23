# ============================================================
# Q34. Check if a String is a Palindrome
# Input: "abba"  Output: true
# Input: "abc"   Output: false
# Input: "madam" Output: true
# ============================================================

def is_palindrome(s):
    return s == s[::-1]

# Two-pointer approach
def is_palindrome_two_pointer(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# Tests
test_cases = ["abba", "abc", "madam", "racecar", "hello", "a", ""]
for s in test_cases:
    print(f"Input: \"{s}\"  =>  isPalindrome: {is_palindrome(s)}")
