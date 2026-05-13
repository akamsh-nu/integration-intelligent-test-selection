# simple in-memory storage for mock
users_db = []

def create_user(name: str, email: str):
    user = {"id": len(users_db) + 1, "name": name, "email": email}
    users_db.append(user)
    return user

def get_users():
    return users_db
