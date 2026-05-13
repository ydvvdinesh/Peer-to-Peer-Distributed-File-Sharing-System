import socket
import threading
import json

HOST = '0.0.0.0'
PORT = 5000

tracker = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
tracker.bind((HOST, PORT))
tracker.listen()

print(f"Tracker running on port {PORT}")

# Store peers and files
peer_data = {}


def handle_peer(client_socket):
    global peer_data

    while True:
        try:
            data = client_socket.recv(4096).decode()

            if not data:
                break

            request = json.loads(data)

            action = request.get("action")

            # Register peer
            if action == "register":

                filename = request["filename"]
                peer_ip = request["ip"]
                peer_port = request["port"]

                if filename not in peer_data:
                    peer_data[filename] = []

                peer_data[filename].append({
                    "ip": peer_ip,
                    "port": peer_port
                })

                response = {
                    "status": "registered"
                }

                client_socket.send(
                    json.dumps(response).encode()
                )

                print(f"Registered {filename} from {peer_ip}:{peer_port}")

            # Get peers
            elif action == "get_peers":

                filename = request["filename"]

                peers = peer_data.get(filename, [])

                response = {
                    "peers": peers
                }

                client_socket.send(
                    json.dumps(response).encode()
                )

        except Exception as e:
            print("Error:", e)
            break

    client_socket.close()


while True:

    client_socket, address = tracker.accept()

    print(f"Peer connected: {address}")

    thread = threading.Thread(
        target=handle_peer,
        args=(client_socket,)
    )

    thread.start()