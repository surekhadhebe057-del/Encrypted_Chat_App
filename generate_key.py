from cryptography.fernet import Fernet
import os

if not os.path.exists("key.key"):
    key = Fernet.generate_key()

    with open("key.key", "wb") as file:
        file.write(key)

    print("Encryption key generated successfully!")
else:
    print("Encryption key already exists!")
