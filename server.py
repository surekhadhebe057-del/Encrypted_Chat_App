import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

clients = []
lock = threading.Lock()


def save_chat_log(data):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("chat_logs.txt", "a") as file:
        file.write(
            f"{timestamp} | {data.decode('ascii')}\n"
        )


def broadcast(message, sender):
    with lock:
        recipients = [
            client for client in clients
            if client != sender
        ]

    for client in recipients:
        try:
            client.sendall(message + b"\n")
        except OSError:
            remove_client(client)


def remove_client(client):
    with lock:
        if client in clients:
            clients.remove(client)

    try:
        client.close()
    except OSError:
        pass


def handle_client(client, address):
    print(f"Client connected: {address}")

    buffer = b""

    try:
        while True:
            data = client.recv(4096)

            if not data:
                break

            buffer += data

            while b"\n" in buffer:
                message, buffer = buffer.split(b"\n", 1)

                if not message:
                    continue

                save_chat_log(message)

                print("Encrypted message saved in chat log.")

                broadcast(message, client)

    except OSError as error:
        print("Client error:", error)

    finally:
        remove_client(client)
        print(f"Client disconnected: {address}")


def start_server():
    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server.bind((HOST, PORT))
    server.listen(5)

    print("Encrypted Chat Server Started!")
    print("Waiting for clients...")
    print("Port:", PORT)

    try:
        while True:
            client, address = server.accept()

            with lock:
                clients.append(client)

            thread = threading.Thread(
                target=handle_client,
                args=(client, address),
                daemon=True
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        with lock:
            connected = clients.copy()
            clients.clear()

        for client in connected:
            client.close()

        server.close()


if __name__ == "__main__":
    start_server()
