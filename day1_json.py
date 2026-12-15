import json
api_response = {
    "status": "success",
    "total_users": 2,
    "users":[
        {"id": 1, "username":"amir", "is_active": True, "roles":["admin", "dev"]},
        {"id": 2, "username":"sara", "is_active": False, "roles":["user"]}
    ]
}
file_path = "data.json"
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(api_response, f, indent=4)
print("1. Data dumped to data.json successfully.")
with open(file_path, "r", encoding="utf-8") as f:
    loaded_data = json.load(f)

print("2. Loaded data type:", type(loaded_data))
print("3. status:", loaded_data["status"])

print("\n--- user list ---")
for user in loaded_data["users"]:
    status_label = "Active" if user["is_active"]else "Inactive"
    print(f"-{user['username']} | status: {status_label} | Roles:{', '.join(user['roles'])}")