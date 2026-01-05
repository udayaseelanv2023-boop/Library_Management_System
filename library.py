# Login Feature

def login(username, password):
    if username == "admin" and password == "admin123":
        print("Login successful")
    else:
        print("Invalid credentials")

login("admin", "admin123")
