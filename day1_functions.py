users = [
    {"id": 1, "name": "Ali", "role": "admin", "is_active": True},
    {"id": 2, "name": "Sara", "role": "user", "is_active": False},
    {"id": 3, "name": "Reza", "role": "user", "is_active": True},
    {"id": 4, "name": "Mahsa", "role": "admin", "is_active": False},
]

def find_user_by_id(users_list: list[dict], user_id: int) -> dict | None:
    for user in users_list:
        if user["id"] == user_id:
            return user
    return None

user_input = input("Please type your id: ")

if user_input.isdigit():
    target_id = int(user_input)
    result = find_user_by_id(users, target_id)

    if result:
        print("user found!:", result)
        print("user email:", result.get("email", "not found"))
    else:
        print("error: user not found!")
else:
    print("error: please try number only!")
