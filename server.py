import socket
import threading
import logging

HOST = "127.0.0.1"
PORT = 5000

clients = set()
lock = threading.Lock()

# Save server activity
logging.basicConfig(
    filename="server.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


def broadcast(message, sender):
    """Send encrypted message to all clients except sender."""

    with lock:
        recipients = [
            client for client in clients
            if client != sender
        ]

    for client in recipients:
        try:
            client.sendall(message)
        except OSError:
            print("A client disconnected.")

            with lock:
                clients.discard(client)

            client.close()


def handle_client(conn, addr):
    """Handle each connected client."""

    print(f"Client connected: {addr}")

    with lock:
        clients.add(conn)

    reader = conn.makefile("rb")

    try:
        while True:
            data = reader.readline()

            if not data:
                break

            print("Encrypted message received from:", addr)

            logging.info(
                "Encrypted message received from %s",
                addr
            )

            # Forward to other clients only
            broadcast(data, conn)

    except OSError as error:
        print("Connection error:", error)

    finally:
        with lock:
            clients.discard(conn)

        reader.close()
        conn.close()

        print(f"Client disconnected: {addr}")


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
    server.listen()

    print("================================")
    print(" ENCRYPTED CHAT SERVER STARTED")
    print("================================")
    print(f"Host: {HOST}")
    print(f"Port: {PORT}")
    print("Waiting for clients...")

    try:
        while True:
            conn, addr = server.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(conn, addr),
                daemon=True
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nServer stopped.")

    finally:
        server.close()


if __name__ == "__main__":
    start_server()
