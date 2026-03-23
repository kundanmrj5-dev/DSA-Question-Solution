# ============================================================
# Q4. Solve the Equation: a³ + a²b + 2a²b + 2ab² + ab² + b³
# Simplify: a³ + 3a²b + 3ab² + b³ = (a + b)³
# ============================================================

def solve_equation(a, b, c):
    # a³ + a²b + 2a²b + 2ab² + ab² + b³
    # = a³ + 3a²b + 3ab² + b³
    # = (a + b)³
    result = a**3 + (a**2)*b + 2*(a**2)*b + 2*a*(b**2) + a*(b**2) + b**3
    return result

# Test
a, b, c = 2, 3, 0
print(f"a = {a}, b = {b}, c = {c}")
print(f"Result of equation a³ + a²b + 2a²b + 2ab² + ab² + b³ = {solve_equation(a, b, c)}")
print(f"Verification using (a+b)³ = {(a + b)**3}")

# Additional test
for a, b, c in [(1, 2, 0), (3, 4, 0), (5, 0, 0)]:
    print(f"solve_equation({a}, {b}, {c}) = {solve_equation(a, b, c)}")
