def multiply_a_b_(a, b):
    return a * b

def rectangle_area(a, b):
    if a <= 0 or b <= 0:
        raise ValueError("Stranice pravougaonika moraju biti pozitivni brojevi.")
    return multiply_a_b_(a, b)

try:
    print(rectangle_area(5, 3))
    print(rectangle_area(-2, 4))
except ValueError as e:
    print("Greška:", e)
