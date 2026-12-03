def getWeather(temperature):
    if temperature < 20:
        return "It's cold"
    elif temperature >= 20 and temperature < 30:
        return "It's warm"
    else:
        return "It's hot"

def divide(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
