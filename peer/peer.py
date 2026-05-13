import socket
import json
import os

TRACKER_IP = '127.0.0.1'
TRACKER_PORT = 5000

PEER_IP = '127.0.0.1'
PEER_PORT = int(input("Enter peer port: "))


# Register file with tracker

def register_file(filename):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.connect((TRACKER_IP, TRACKER_PORT))

    request = {
        "action": "register",
        "filename": filename,
        "ip": PEER_IP,
        "port": PEER_PORT
    }

    client.send(json.dumps(request).encode())

    response = client.recv(4096).decode()

    print("Tracker response:", response)

    client.close()


# Get peers for file

def get_peers(filename):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    client.connect((TRACKER_IP, TRACKER_PORT))

    request = {
        "action": "get_peers",
        "filename": filename
    }

    client.send(json.dumps(request).encode())

    response = json.loads(client.recv(4096).decode())

    print("Available peers:")

    for peer in response['peers']:
        print(peer)

    client.close()


if __name__ == "__main__":
    files = os.listdir("shared")

    for file in files:
        register_file(file)

    get_peers("sample.txt")