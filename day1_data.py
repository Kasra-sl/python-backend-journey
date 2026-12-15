users = [
    {"id": 1, "name": "Ali", "role": "admin", "is_active": True},
    {"id": 2, "name": "Sara", "role": "user", "is_active": False},
    {"id": 3, "name": "Reza", "role": "user", "is_active": True},
    {"id": 4, "name": "Mahsa", "role": "admin", "is_active": False},
]
active_users = [user["name"] for user in users if user["is_active"]] 
print("active users:", active_users) 
user_map = {user["id"]: user["name"] for user in users}
print("user map", user_map)
