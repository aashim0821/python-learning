# The Blueprint (Class)
class User:
    # This is the "constructor" - it runs automatically when you create a User
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.is_active = True  # Default value

    # This is a method (a function inside a class)
    def display_info(self):
        print(f"User: {self.username}, Email: {self.email}")

    # --- YOUR CHALLENGE ---
    # 1. Create a method here called: def deactivate_account(self):
    # 2. Inside the method, set self.is_active = False
    # 3. Print a message saying the account is deactivated.
    def deactivate_account(self):
        self.is_active = False
        print("Account has been deactivated.")


# Creating Objects from the Blueprint
user1 = User("aashim_dev", "aashim@example.com")
user2 = User("hacker_man", "hacker@example.com")

# Using the objects
user1.display_info()
user2.display_info()

# --- YOUR CHALLENGE ---
# 4. Call user1.deactivate_account() here
user1.deactivate_account()
# 5. Print user1.is_active to verify it is False!
print(user1.is_active)