HOST = "127.0.0.1"
PORT = 5000
BUFFER_SIZE = 1024
ENCODING = "utf-8"

import socket
import threading
from Shared.config import HOST, PORT, BUFFER_SIZE, ENCODING

def receive(sock):
    while True:
        try:
            msg = sock.recv(BUFFER_SIZE).decode(ENCODING)
            print("\n" + msg)
        except:
            break

def start_client(username):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))

    threading.Thread(target=receive, args=(sock,), daemon=True).start()

    while True:
        text = input("> ")
        if text.lower() == "quit":
            break
        sock.send(f"{username}: {text}".encode(ENCODING))

if __name__ == "__main__":
    user = input("Enter username: ")
    start_client(user)
