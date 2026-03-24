# poc_clean.py

def get_user(username):
    users = {
        "alice": {"password": "hunter2", "role": "admin"},
        "bob":   {"password": "password", "role": "guest"},
    }
    return users.get(username)

def login(username, password):
    user = get_user(username)
    if user is None:
        return None, "User not found"
    if user["password"] != password:
        return None, "Wrong password"
    return user["role"], "Login successful"

def get_dashboard(role):
    if role == "admin":
        return "SECRET PANEL: user list, logs, system config"
    return "Guest dashboard: public info only"

print("=== poc_clean.py ===")
print()

for username, password in [("bob", "password"), ("alice", "hunter2")]:
    role, message = login(username, password)
    print(f"User    : {username}")
    print(f"Status  : {message}")
    print(f"Role    : {role}")
    print(f"Access  : {get_dashboard(role)}")
    print()

print("bob is guest  — gets guest panel.  alice is admin — gets admin panel.")
