def check_username_exists(users, username):
    return any(user["username"] == username for user in users)
