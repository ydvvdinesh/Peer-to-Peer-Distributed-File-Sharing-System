import os
import hashlib
import json

CHUNK_SIZE = 10

HASH_FILE = "metadata/hashes.json"


def create_chunks(file_path, output_folder="chunks"):

    filename = os.path.basename(file_path)

    hashes = {}

    with open(file_path, 'rb') as file:

        chunk_number = 0

        while True:

            data = file.read(CHUNK_SIZE)

            if not data:
                break

            chunk_name = f"{filename}.part{chunk_number}"

            chunk_path = os.path.join(
                output_folder,
                chunk_name
            )

            with open(chunk_path, 'wb') as chunk_file:
                chunk_file.write(data)

            sha1 = hashlib.sha1(data).hexdigest()

            hashes[chunk_name] = sha1

            print(f"Created {chunk_name}")

            chunk_number += 1

    with open(HASH_FILE, 'w') as hash_file:
        json.dump(hashes, hash_file, indent=4)

    print("Hashes saved successfully")


if __name__ == "__main__":

    create_chunks("shared/sample.txt")