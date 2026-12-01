# User 1: Has notifications configured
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


# Function to check notification settings
def is_notified(user):
    settings = user.get("settings")

    if settings is None:
        return False

    return settings.get("notifications", False)


# Print the result for each user
print(is_notified(user1))
print(is_notified(user2))
print(is_notified(user3))