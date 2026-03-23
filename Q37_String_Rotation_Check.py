# ============================================================
# Q37. String Rotation Check
# s can become goal after some number of left-shifts
# Input: s="abcde", goal="cdeab"  Output: true
# Input: s="abcde", goal="abced"  Output: false
# ============================================================

def rotate_string(s, goal):
    if len(s) != len(goal):
        return False
    # If goal is a rotation of s, it must appear in s+s
    return goal in (s + s)

# Tests
test_cases = [
    ("abcde", "cdeab"),   # True
    ("abcde", "abced"),   # False
    ("abc", "cab"),       # True
    ("aa", "aa"),         # True
]

for s, goal in test_cases:
    print(f"s=\"{s}\", goal=\"{goal}\"  =>  isRotation: {rotate_string(s, goal)}")
