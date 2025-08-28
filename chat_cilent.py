import socket
import threading
import sys

from datetime import datetime

HOST = '127.0.0.1'
PORT = 55555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Ask for a username
username = input("Enter your username: ")
client.send(username.encode('utf-8'))

def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'EXIT':
                print("Disconnected by server.")
                break
            print("\n" + message)
        except:
            break
    client.close()
    sys.exit()

def send_messages():
    while True:
        message = input()
        if message.lower() == 'exit':
            client.send('EXIT'.encode('utf-8'))
            print("You have left the chat.")
            client.close()
            sys.exit()

        client.send(message.encode('utf-8'))

threading.Thread(target=receive_messages, daemon=True).start()
send_messages()


