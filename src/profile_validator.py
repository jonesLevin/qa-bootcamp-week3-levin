
user1 = {
    "id": 1,
    "username": "JohnDoe",
    "settings": {"notifications": True},
}

user2 = {
    "id": 2,
    "username": "JaneDoe",
    "settings": {"notifications": False},
}

user3 = {
    "id": 3,
    "username": "SamSmith",
}

user4 = {
    "id": 4,
    "username": "AnnSmith",
    "settings": {}
}

def is_notified(user: dict) -> bool:
    """Return the notification value or False when setting or notification is missing."""
    settings = user.get("settings")
    if settings is None: 
        return False

    notifications = settings.get("notifications")
    return notifications if notifications is not None else False


print(f'User: {user1["username"]} is notified: {is_notified(user1)}')
print(f'User: {user2["username"]} is notified: {is_notified(user2)}')
print(f'User: {user3["username"]} is notified: {is_notified(user3)}')
print(f'User: {user4["username"]} is notified: {is_notified(user4)}')