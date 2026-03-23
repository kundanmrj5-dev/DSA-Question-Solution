# ============================================================
# Q29. Run-Length Encoding (String Compression)
# Input: "aabbbbeeeeffggg"
# Output: "a2b4e4f2g3"
# ============================================================

def run_length_encode(s):
    if not s:
        return ""
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result.append(s[i - 1] + str(count))
            count = 1
    result.append(s[-1] + str(count))
    return "".join(result)

# Tests
test_cases = [
    "aabbbbeeeeffggg",   # Expected: a2b4e4f2g3
    "aaaa",              # Expected: a4
    "abcd",              # Expected: a1b1c1d1
    "aabbcc",            # Expected: a2b2c2
]

for s in test_cases:
    print(f"Input:  {s}")
    print(f"Output: {run_length_encode(s)}")
