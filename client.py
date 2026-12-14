import socket
import threading
import base64
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

HOST = "127.0.0.1"
PORT = 5000


def receive_messages(reader, aes):
    while True:
        try:
            data = reader.readline()

            if not data:
                print("\nServer disconnected.")
                break

            packet = base64.b64decode(data.strip())

            nonce = packet[:12]
            ciphertext = packet[12:]

            message = aes.decrypt(
                nonce,
                ciphertext,
                None
            ).decode("utf-8")

            print(f"\nReceived: {message}")

        except Exception:
            print("\nMessage could not be decrypted.")
            break


def start_client():

    # Load shared AES key
    try:
        with open("key.key", "rb") as file:
            key = file.read()
    except FileNotFoundError:
        print("Error: key.key file not found.")
        return

    aes = AESGCM(key)

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    try:
        client.connect((HOST, PORT))

        print("Connected to Encrypted Chat Server!")

        reader = client.makefile("rb")

        thread = threading.Thread(
            target=receive_messages,
            args=(reader, aes),
            daemon=True
        )

        thread.start()

        while True:
            message = input("Enter message (or exit): ")

            if message.lower() == "exit":
                break

            if not message:
                continue

            # Generate a unique nonce
            nonce = os.urandom(12)

            # Encrypt message
            ciphertext = aes.encrypt(
                nonce,
                message.encode("utf-8"),
                None
            )

            packet = base64.b64encode(
                nonce + ciphertext
            ) + b"\n"

            client.sendall(packet)

    except ConnectionRefusedError:
        print("Error: Server is not running.")

    except OSError as error:
        print("Connection error:", error)

    finally:
        client.close()
        print("Client closed.")


if __name__ == "__main__":
    start_client()
