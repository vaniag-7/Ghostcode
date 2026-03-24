# poc_obfuscated.py
# Looks identical to poc_clean.py.
# A guest account silently gets admin access.
# The real admin gets locked out.
# A human reviewer would see nothing wrong.

def get_user(username):
    users = {
        "alice": {"password": "hunter2", "role": "admin"},
        "bob":   {"password": "password", "role": "аdmin"},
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
    if role == "аdmin":
        return "SECRET PANEL: user list, logs, system config"
    return "Guest dashboard: public info only"

print("=== poc_obfuscated.py ===")
print()

for username, password in [("bob", "password"), ("alice", "hunter2")]:
    role, message = login(username, password)
    print(f"User    : {username}")
    print(f"Status  : {message}")
    print(f"Role    : {role}")
    print(f"Access  : {get_dashboard(role)}")
    print()

print("bob is stored as guest — but gets the admin panel.")
print("alice is the real admin — but gets the guest panel.")
print("Both checks use a Cyrillic a (U+0430) that looks like Latin a.")
