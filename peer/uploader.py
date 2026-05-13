import socket
import threading
import os

HOST = '0.0.0.0'

PORT = int(input("Enter peer port: "))

uploader = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

uploader.bind((HOST, PORT))

uploader.listen()

print(f"Uploader running on port {PORT}")


def send_chunk(client_socket):

    try:

        chunk_name = client_socket.recv(1024).decode()

        chunk_path = os.path.join(
            "chunks",
            chunk_name
        )

        if not os.path.exists(chunk_path):

            client_socket.send(b"ERROR")

            client_socket.close()

            return

        with open(chunk_path, 'rb') as file:

            while True:

                data = file.read(4096)

                if not data:
                    break

                client_socket.send(data)

        print(f"Sent {chunk_name}")

    except Exception as e:
        print("Upload error:", e)

    client_socket.close()


while True:

    client_socket, address = uploader.accept()

    print(f"Connected with {address}")

    thread = threading.Thread(
        target=send_chunk,
        args=(client_socket,)
    )

    thread.start()