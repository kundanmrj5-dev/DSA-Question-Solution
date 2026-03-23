# ============================================================
# Q1. Check if a Number is Prime
# Input: Number: 29
# Output: True
# ============================================================

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Test
number = 29
result = is_prime(number)
print(f"Number: {number}")
print(f"Output: {result}")

# Additional tests
for num in [1, 2, 3, 4, 17, 29, 36, 97]:
    print(f"is_prime({num}) = {is_prime(num)}")
