x = 12
y = 12

# if/else statament
if x > y:
    print(f"{x} is greater than {y}")
else:
    print(f"{y} is greater than {x}")

# elif statement
if x > y:
    print(f"{x} is greater than {y}")
elif x == y :
    print(f"{x} is equal to {y}")
else:
    print(f"{y} is greater than {x}")

# Nested if statement
if x > 10:
    if y > 10:
        print(f"{x} and {y} are greater than 10")
    else:
        print(f"{x} is greater than 10 but {y} is not")

# Logical operators i.e and, or, not
a = 200
b = 150

if a > 100 and b > 100:
    print(f"{a} and {b} are greater than 100")

if a > 100 or b < 100:
    print(f"{a} is greater than 100 or {b} is less than 100")

if not a < 100:
    print(f"{a} is not less than 100")