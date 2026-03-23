# ============================================================
# Q7. Find Factors of a Given Number
# - Negative input: ignore sign
# - Zero input: "No Factors"
# Input: 54  Output: 1,2,3,6,9,18,27,54
# ============================================================

def find_factors(n):
    n = abs(n)
    if n == 0:
        return "No Factors"
    factors = [i for i in range(1, n + 1) if n % i == 0]
    return ",".join(map(str, factors))

# Tests
for num in [54, -54, 0, 1, 12]:
    print(f"find_factors({num}) => {find_factors(num)}")
