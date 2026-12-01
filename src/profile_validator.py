
user1 = {
    "id": 1,
    "username": "JohnDoe",
    "setting": {"notification": True},
}

user2 = {
    "id": 2,
    "username": "JaneDoe",
    "setting": {"notification": False},
}

user3 = {
    "id": 3,
    "username": "SamSmith",
}


def is_notified(user: dict) -> bool:
    """Return the notification value or False when setting or notification is missing."""
    setting = user.get("setting")
    if setting is None: 
        return False

    notification = setting.get("notification")
    return notification if notification is not None else False


print(is_notified(user1))
print(is_notified(user2))
print(is_notified(user3))