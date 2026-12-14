Encrypted Chat App

Project Information

- Project Name: Encrypted Chat App
- Internship: SyntexHub
- Domain: Cyber Security
- Programming Language: Python
- Operating System: Ubuntu Linux

1. Introduction

The Encrypted Chat App is a Python-based client-server messaging application. It allows multiple clients to communicate securely by encrypting messages using AES encryption before sending them over a TCP connection.
The server forwards encrypted messages to the receiving clients without decrypting them.

2. Objectives

- To understand AES encryption and decryption.
- To implement TCP socket communication.
- To develop a client-server chat application.
- To support multiple connected clients.
- To understand secure key handling.
- To maintain server activity logs.

3. Technologies Used

- Python 3
- Ubuntu Linux
- TCP Socket Programming
- AES-256-GCM Encryption
- Cryptography Library
- Threading
- Logging

 4. Project Features

1. AES-256-GCM message encryption.
2. Secure message decryption.
3. TCP client-server communication.
4. Multiple client connections.
5. Automatic nonce generation for every message.
6. Server activity logging.
7. Message forwarding without server-side decryption.

5. Project Files

File| Description
"server.py"| Handles client connections and forwards messages
"client.py"| Encrypts, sends and receives messages
"generate_key.py"| Generates AES encryption key
"key.key"| Stores the shared encryption key
"requirements.txt"| Contains required Python library
"server.log"| Stores server activity logs

6. Installation

sudo apt install python3-venv
python3 -m venv venv
source venv/bin/activate
pip install cryptography

7. Generate Encryption Key

python3 generate_key.py
The program generates a 256-bit AES key and saves it in "key.key".
Both clients must use the same securely shared key.

8. How to Run the Project

Terminal 1 – Start Server
python3 server.py

Terminal 2 – Start Client A
python3 client.py

Terminal 3 – Start Client B
python3 client.py

9. Testing

Client A sends:
Hello

Client B receives:
Received: Hello

The server forwards the encrypted message from Client A to Client B. Client B decrypts and displays the original message.

10. Expected Results

- Server starts successfully.
- Multiple clients connect to the server.
- Messages are encrypted before transmission.
- Receiving clients decrypt and display messages.
- Server activity is recorded in the log file.

11. Security Considerations

- Keep the AES key private.
- Do not upload "key.key" to GitHub.
- Use a fresh nonce for every encrypted message.
- This project is an educational localhost prototype.
- Secure key exchange and authenticated client connections are required before deployment over an untrusted network.

12. Conclusion

The Encrypted Chat App demonstrates the practical implementation of AES encryption, TCP socket programming and client-server communication using Python.

This project helped develop practical knowledge of cryptography and secure communication concepts.


