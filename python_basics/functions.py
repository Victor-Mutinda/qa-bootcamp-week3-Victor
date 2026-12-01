# Function is a block of code that runs when called.

# to define defaults we use the = operator in the function definition

def sayHello(name = "World"):
    print(f"Hello {name}")

sayHello("Victor")
sayHello()

# return values
def getTotal(num1, num2):
    total = num1 + num2
    return total

answer = getTotal(10,20)
print(answer)

# Lambda functions is a small anonymous function
# It can take any number of arguments, but can only have one expression.

getSum = lambda num1, num2: num1 + num2
print(getSum(10,3))