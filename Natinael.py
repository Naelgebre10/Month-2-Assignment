"""
Advantra Authentication System
--------------------------------
A simple in-memory authentication system for an EdTech web app.
Supports user registration, login, removal, and password updates.
"""

# In-memory user store
users = {}
next_user_id = 1  # Auto-incrementing user ID


def register(email: str, name: str, password: str) -> dict:
    """Register a new user with email, name, and password."""

    global next_user_id

    # Basic email check
    if "@" not in email:
        return {"status": "error", "message": "Invalid email address"}

    # Password rules: at least 8 chars + one digit
    if len(password) < 8 or not any(c.isdigit() for c in password):
        return {"status": "error", "message": "Password must be at least 8 characters and contain a number"}

    # Ensure email is unique
    for u in users.values():
        if u["email"] == email:
            return {"status": "error", "message": "User email already taken"}

    # Create user record
    user_id = next_user_id
    users[user_id] = {
        "email": email,
        "name": name,
        "password": password,
        "is_admin": False
    }
    next_user_id += 1

    return {"status": "success", "message": "User registered successfully", "user_id": user_id}


def login(email: str, password: str) -> dict:
    """Log a user in if credentials match."""

    for uid, user in users.items():
        if user["email"] == email and user["password"] == password:
            return {"status": "success", "message": "Login successful", "user_id": uid}

    return {"status": "error", "message": "Invalid email or password"}


def remove_user(user_id: int) -> dict:
    """Remove a user by their ID."""

    if user_id not in users:
        return {"status": "error", "message": "User not found"}

    del users[user_id]
    return {"status": "success", "message": "User removed successfully"}


# ----- Bonus Features -----

def list_users() -> list:
    """Return all users (excluding passwords)."""

    return [
        {"id": uid, "email": u["email"], "name": u["name"]}
        for uid, u in users.items()
    ]


def update_password(user_id: int, old_password: str, new_password: str) -> dict:
    """Update password if old one matches and new one is valid."""

    if user_id not in users:
        return {"status": "error", "message": "User not found"}

    if users[user_id]["password"] != old_password:
        return {"status": "error", "message": "Old password is incorrect"}

    if len(new_password) < 8 or not any(c.isdigit() for c in new_password):
        return {"status": "error", "message": "New password must be at least 8 characters and contain a number"}

    users[user_id]["password"] = new_password
    return {"status": "success", "message": "Password updated successfully"}
