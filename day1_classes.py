from dataclasses import dataclass

@dataclass
class User:
    id: int
    name: str
    role: str
    is_active: bool = True
    email: str | None = None


user1 = User(id=1, name="Ali", role="Admin")

print("User 1 name:", user1.name)
print("User 1 active status:", user1.is_active)
print("User 1 email:", user1.email)
print("User object:", user1)

user2 = User(id=2, name="sara", role="user", is_active=False,  email="sara@gmail.com")
print(user2)