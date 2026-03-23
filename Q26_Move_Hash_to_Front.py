# ============================================================
# Q26. Move all '#' characters to the front of the string
# Input: "Move#Hash#to#Front"
# Output: "###MoveHashtoFront"
# ============================================================

def move_hash_to_front(s):
    hashes = s.count('#')
    letters = s.replace('#', '')
    return '#' * hashes + letters

# Tests
test_cases = [
    "Move#Hash#to#Front",
    "###abc",
    "abc###",
    "a#b#c#d",
    "nohashhere",
]

for s in test_cases:
    print(f"Input:  {s}")
    print(f"Output: {move_hash_to_front(s)}")
