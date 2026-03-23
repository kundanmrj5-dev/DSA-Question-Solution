# ============================================================
# Q28. Counting Valleys
# A valley = sequence of steps below sea level
# Input: "UDDDUDUU"  Output: 1
# ============================================================

def counting_valleys(steps):
    level = 0
    valleys = 0
    for step in steps:
        prev_level = level
        level += 1 if step == 'U' else -1
        # A valley is completed when we return to sea level from below
        if prev_level < 0 and level == 0:
            valleys += 1
    return valleys

# Tests
test_cases = [
    "UDDDUDUU",   # Expected: 1
    "DDUUUUDD",   # Expected: 1
    "UDUD",       # Expected: 2
    "UUDD",       # Expected: 0
]

for steps in test_cases:
    print(f"Steps: {steps}  =>  Valleys: {counting_valleys(steps)}")
