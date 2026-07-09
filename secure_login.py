import hashlib

stored_username = "admin"

# SHA-256 hash of "admin123"
stored_password_hash = hashlib.sha256("admin123".encode()).hexdigest()

username = input("Enter Username: ")
password = input("Enter Password: ")

entered_password_hash = hashlib.sha256(password.encode()).hexdigest()

if username == stored_username and entered_password_hash == stored_password_hash:
    print("Login Successful")
else:
    print("Invalid Username or Password")