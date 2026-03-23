# ============================================================
# Q5. Total Tyres in Each Dealership
# Cars have 4 tyres, Bikes have 2 tyres
# Input: 3 dealerships -> (cars, bikes) per dealership
# ============================================================

def calculate_tyres(dealerships):
    results = []
    for cars, bikes in dealerships:
        tyres = (cars * 4) + (bikes * 2)
        results.append(tyres)
    return results

# Test with sample input
num_dealerships = 3
dealerships = [(4, 2), (4, 0), (1, 2)]

tyres = calculate_tyres(dealerships)
for t in tyres:
    print(t)

print(f"\nThere are total {num_dealerships} dealerships")
for i, (cars, bikes) in enumerate(dealerships, 1):
    print(f"dealerships{i} contains {cars} cars and {bikes} bikes")

print()
for i, ((cars, bikes), t) in enumerate(zip(dealerships, tyres), 1):
    print(f"Total number of tyres in dealerships{i} is ({cars} × 4) + ({bikes} × 2) = {t}")
