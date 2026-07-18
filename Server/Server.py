import socket
import threading
from Shared.config import HOST, PORT, BUFFER_SIZE, ENCODING

clients = []

def broadcast(message, sender=None):
    for client in clients:
        if client != sender:
            try:
                client.send(message)
            except:
                clients.remove(client)

def handle_client(client_socket, address):
    print(f"[CONNECTED] {address}")
    clients.append(client_socket)

    while True:
        try:
            msg = client_socket.recv(BUFFER_SIZE)
            if not msg:
                break
            broadcast(msg, sender=client_socket)
        except:
            break

    print(f"[DISCONNECTED] {address}")
    clients.remove(client_socket)
    client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER STARTED] {HOST}:{PORT}")

    while True:
        client_socket, address = server.accept()
        threading.Thread(target=handle_client, args=(client_socket, address), daemon=True).start()

if __name__ == "__main__":
    start_server()