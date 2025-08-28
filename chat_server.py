import socket
import threading
from datetime import datetime

HOST = '127.0.0.1'
PORT = 55555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
usernames = {}  # socket -> username mapping

def broadcast(message, sender_socket=None):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message)
            except:
                client.close()
                clients.remove(client)

def handle_client(client_socket, client_address):
    try:
        # Get username first
        username = client_socket.recv(1024).decode('utf-8')
        usernames[client_socket] = username
        welcome_msg = f"[{get_time()}] {username} joined the chat."
        print(welcome_msg)
        broadcast(welcome_msg.encode('utf-8'))

        while True:
            message = client_socket.recv(1024)
            if not message:
                break

            decoded = message.decode('utf-8')
            if decoded == 'EXIT':
                break

            full_message = f"[{get_time()}] {username}: {decoded}"
            print(full_message)
            broadcast(full_message.encode('utf-8'), client_socket)

    except:
        pass
    finally:
        if client_socket in clients:
            clients.remove(client_socket)
        leave_msg = f"[{get_time()}] {usernames.get(client_socket, 'Unknown')} left the chat."
        print(leave_msg)
        broadcast(leave_msg.encode('utf-8'))
        client_socket.close()
        usernames.pop(client_socket, None)

def server_input():
    while True:
        message = input()
        if message.lower() == 'exit':
            print("Shutting down server...")
            broadcast('EXIT'.encode('utf-8'))
            for client in clients:
                client.close()
            server.close()
            break

        full_message = f"[{get_time()}] Server: {message}"
        print(full_message)
        broadcast(full_message.encode('utf-8'))

def get_time():
    return datetime.now().strftime("%H:%M:%S")

print(f"[Server Started] Listening on {HOST}:{PORT}")

threading.Thread(target=server_input, daemon=True).start()

while True:
    try:
        client_socket, client_address = server.accept()
        clients.append(client_socket)
        threading.Thread(target=handle_client, args=(client_socket, client_address)).start()
    except:
        break


