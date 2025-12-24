import hashlib

def hash_password(password):
    # Convert password to bytes
    password_bytes = password.encode('utf-8')

    # Create SHA-256 hash
    hashed_password = hashlib.sha256(password_bytes).hexdigest()

    return hashed_password


# Example usage
user_password = input("Enter your password: ")
hashed = hash_password(user_password)

print("Hashed Password:", hashed)
