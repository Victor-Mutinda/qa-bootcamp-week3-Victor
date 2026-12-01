# A dictionary is a collection of key-value pairs. Each key is unique and maps to a value.
# creating a dictionary
friend = {
    "first_name" : "Bakari",
    "nickName" : "Baks",
    "age" : 1
}

# creating a dict using dict() constructor
friend2 = dict(first_name="Annette", nickName="Glitch", age=2)

print(type(friend))
print(friend["first_name"])

print(type(friend2))
# Get value
print(friend2["first_name"])

# getting through use of get() method
print(friend2.get("nickName"))

# adding new key-value pair
friend2["Gender"] = "Female"

print(friend2)

# getting all keys
print(friend2.keys())