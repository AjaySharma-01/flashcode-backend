from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)

password = "123456"

hashed = hash_password(password)

print("Hash:", hashed)

print("Verify:", verify_password(password, hashed))

token = create_access_token(
    {"sub": "ajay@gmail.com"}
)

print("JWT:", token)