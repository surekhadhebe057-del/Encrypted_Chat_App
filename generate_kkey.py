from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Generate a 256-bit AES key
key = AESGCM.generate_key(bit_length=256)

# Save the key
with open("key.key", "wb") as file:
    file.write(key)

print("AES encryption key generated successfully!")

