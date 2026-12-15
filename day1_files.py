users_to_save = ["Ali,admin", "Sara,user", "Reza,user"]
with open("users.txt", "w", encoding="utf-8") as f:
    for user in users_to_save:
        f.write(user + "\n")
print("1. Data saved successfully.")
try:
    with open("users.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
        print("2. Raw lines from file:", lines)
        clean_users = [line.strip().split(",") for line in lines]
        print("3. clean users:",clean_users)
except FileNotFoundError:
    print("Error: the file does not exist!")