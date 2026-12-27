def validate_login(username, password):
    valid_users = {
        "admin": "admin123",
        "user1": "password123",
        "guest": "guest123"
    }

    if username in valid_users:
        return valid_users[username] == password

    return False