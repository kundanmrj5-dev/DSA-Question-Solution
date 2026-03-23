# ============================================================
# Q30. Reverse a String
# Input: "GLA"       Output: "ALG"
# Input: "Capgemini" Output: "inimegpaC"
# ============================================================

def reverse_string(s):
    return s[::-1]

# Two-pointer in-place approach (on list)
def reverse_string_inplace(s):
    chars = list(s)
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)

# Tests
test_cases = ["GLA", "for", "a", "Capgemini"]
for s in test_cases:
    print(f"Input: \"{s}\"  =>  Output: \"{reverse_string(s)}\"")
