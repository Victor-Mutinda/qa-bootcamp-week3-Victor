# Function is a block of code that runs when called.
# to define defaults we use the = operator in the function definition
def say_hello(name = "World"):
    print(f"Hello {name}")

say_hello("Victor")
say_hello()

# return values
def get_total(num1, num2):
    total = num1 + num2
    return total

answer = get_total(10,20)
print(answer)

# Lambda functions is a small anonymous function
# It can take any number of arguments, but can only have one expression.

get_sum = lambda num1, num2: num1 + num2
print(get_sum(10,3))