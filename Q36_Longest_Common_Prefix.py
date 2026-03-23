# ============================================================
# Q36. Longest Common Prefix
# Input: ["flower","flow","flight"]  Output: "fl"
# Input: ["dog","racecar","car"]     Output: ""
# ============================================================

def longest_common_prefix(strs):
    if not strs:
        return ""
    prefix = strs[0]
    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

# Tests
test_cases = [
    ["flower", "flow", "flight"],   # Expected: "fl"
    ["dog", "racecar", "car"],      # Expected: ""
    ["interview", "interact", "interface"],  # Expected: "inter"
    ["a"],                          # Expected: "a"
]

for strs in test_cases:
    print(f"Input: {strs}")
    print(f"Longest Common Prefix: \"{longest_common_prefix(strs)}\"")
