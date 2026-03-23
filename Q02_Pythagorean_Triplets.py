# ============================================================
# Q2. Pythagorean Triplets
# Generate all Pythagorean triplets with values < given limit
# Input: limit = 20
# Output: 3 4 5 / 8 6 10 / 5 12 13 / 15 8 17 / 12 16 20
# ============================================================

def pythagorean_triplets(limit):
    triplets = []
    for a in range(1, limit + 1):
        for b in range(a, limit + 1):
            c_sq = a * a + b * b
            c = int(c_sq ** 0.5)
            if c * c == c_sq and c <= limit:
                triplets.append((a, b, c))
    return triplets

# Test
limit = 20
print(f"Pythagorean Triplets with values <= {limit}:")
for triplet in pythagorean_triplets(limit):
    print(triplet[0], triplet[1], triplet[2])
