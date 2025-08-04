# Accept lengths of three sides
a = float(input("Enter first side: "))
b = float(input("Enter second side: "))
c = float(input("Enter third side: "))

# Sort sides so the largest is assumed to be the hypotenuse
sides = sorted([a, b, c])

# Check Pythagorean Theorem: a² + b² = c²
if round(sides[0]**2 + sides[1]**2, 5) == round(sides[2]**2, 5):
    print("It is a right triangle.")
else:
    print("It is not a right triangle.")
