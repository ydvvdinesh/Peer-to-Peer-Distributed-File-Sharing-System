import socket
import threading
import os
import hashlib
import json

DOWNLOAD_FOLDER = "downloads"

HASH_FILE = "metadata/hashes.json"

STATE_FILE = "metadata/download_state.json"

TEMP_FOLDER = "temp_chunks"

# CREATE TEMP FOLDER
os.makedirs(TEMP_FOLDER, exist_ok=True)

# CREATE DOWNLOAD FOLDER
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


# Load download state
def load_state():

    if not os.path.exists(STATE_FILE):
        return {}

    with open(STATE_FILE, 'r') as file:
        return json.load(file)


# Save download state
def save_state(state):

    with open(STATE_FILE, 'w') as file:
        json.dump(state, file, indent=4)


# Verify chunk
def verify_chunk(chunk_name, data):

    with open(HASH_FILE, 'r') as file:
        hashes = json.load(file)

    original_hash = hashes.get(chunk_name)

    downloaded_hash = hashlib.sha1(data).hexdigest()

    return original_hash == downloaded_hash


# Download chunk
def download_chunk(peer_ip, peer_port, chunk_name):

    state = load_state()

    # Resume support
    if state.get(chunk_name):

        print(f"{chunk_name} already downloaded")

        return

    try:

        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        client.settimeout(5)

        client.connect((peer_ip, peer_port))

        # REQUEST CHUNK
        client.send(chunk_name.encode())

        chunk_data = b""

        while True:

            data = client.recv(4096)

            if not data:
                break

            chunk_data += data

        client.close()

        # VERIFY HASH
        if verify_chunk(chunk_name, chunk_data):

            # SAVE TEMP CHUNK
            save_path = os.path.join(
                TEMP_FOLDER,
                chunk_name
            )

            with open(save_path, 'wb') as file:
                file.write(chunk_data)

            # UPDATE STATE
            state[chunk_name] = True

            save_state(state)

            print(f"Downloaded and verified {chunk_name}")

        else:

            print(f"Hash mismatch for {chunk_name}")

    except Exception as e:

        print("Download error:", e)


# Merge chunks
def merge_chunks(filename):

    output_path = os.path.join(
        DOWNLOAD_FOLDER,
        filename
    )

    # SORT CHUNKS PROPERLY
    chunk_files = sorted(
        os.listdir(TEMP_FOLDER),
        key=lambda x: int(x.split("part")[1])
    )

    with open(output_path, 'wb') as output_file:

        for chunk_name in chunk_files:

            chunk_path = os.path.join(
                TEMP_FOLDER,
                chunk_name
            )

            with open(chunk_path, 'rb') as chunk_file:

                output_file.write(
                    chunk_file.read()
                )

            # DELETE TEMP CHUNK
            os.remove(chunk_path)

    # REMOVE TEMP FOLDER
    os.rmdir(TEMP_FOLDER)

    print(f"Merged file saved as {output_path}")


# MAIN
if __name__ == "__main__":

    peer_ip = '127.0.0.1'

    peer_port = 6000

    # AUTO DETECT CHUNKS
    chunks = []

    for file in os.listdir("chunks"):

        if file.startswith("sample.txt"):
            chunks.append(file)

    # SORT CHUNKS
    chunks.sort(
        key=lambda x: int(x.split("part")[1])
    )

    threads = []

    # START DOWNLOAD THREADS
    for chunk in chunks:

        thread = threading.Thread(
            target=download_chunk,
            args=(peer_ip, peer_port, chunk)
        )

        thread.start()

        threads.append(thread)

    # WAIT FOR ALL THREADS
    for thread in threads:
        thread.join()

    # MERGE ALL CHUNKS
    merge_chunks("sample.txt")