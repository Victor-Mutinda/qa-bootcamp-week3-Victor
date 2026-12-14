# User 1: Has notifications enabled
user1 = {
    "name": "Alice",
    "settings": {
        "notifications": True
    }
}


# User 2: Has no settings
user2 = {
    "name": "Bob"
}

# User 3: Has settings but no notifications
user3 = {
    "name": "Charlie",
    "settings": {}
}

# User 4: Has notifications disabled
user4 = {
    "name" : "David",
    "settings": {
        "notifications": False
    }
}

# Function to check notification settings
def is_notified(user):
    settings = user.get("settings")

    if settings is None:
        return False

    return settings.get("notifications", False)


# Print the result for each user
print(user1.get("name") + ": " + str(is_notified(user1)))
print(user2.get("name") + ": " + str(is_notified(user2)))
print(user3.get("name") + ": "+ str(is_notified(user3)))
print(user4.get("name") + ": " + str(is_notified(user4)))