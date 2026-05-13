# Peer-to-Peer Distributed File Sharing System

## Features

- Peer-to-peer architecture
- Tracker server
- File chunking
- Parallel downloads
- SHA-1 integrity verification
- Multithreading
- Chunk merging
- Distributed file sharing

## Tech Stack

- Python
- Socket Programming
- Threading
- Hashlib
- JSON

## Run Project

### Start Tracker

python tracker/tracker.py

### Create Chunks

python peer/chunk_manager.py

### Start Uploader

python peer/uploader.py

### Register Peer

python peer/peer.py

### Download Chunks

python peer/downloader.py

## Folder Structure

shared/
- original files

chunks/
- generated chunks

downloads/
- downloaded files

metadata/
- hashes


how to run 

You and your friend can share files between laptops connected to the same Wi-Fi.

HOW YOUR SYSTEM WILL WORK
Your Laptop  ←→  Friend Laptop
        ↘      Tracker Server

One laptop runs:

tracker
uploader

Other laptop runs:

downloader

Both laptops must be on the SAME Wi-Fi.

STEP 1 — FIND YOUR IP ADDRESS

On the laptop running tracker/uploader:

Open terminal:

Windows
ipconfig

Find:

IPv4 Address

Example:

192.168.1.5

This is your local network IP.

STEP 2 — CHANGE TRACKER IP

Inside peer.py

Replace:

TRACKER_IP = '127.0.0.1'

with:

TRACKER_IP = '192.168.1.5'

Use YOUR laptop IP.

STEP 3 — CHANGE DOWNLOADER PEER IP

Inside downloader.py

Replace:

peer_ip = '127.0.0.1'

with:

peer_ip = '192.168.1.5'

Again use uploader laptop IP.

STEP 4 — ALLOW FIREWALL ACCESS

VERY IMPORTANT.

When Python asks:

Allow access on private networks?

Click:

ALLOW

Otherwise sockets will fail.

STEP 5 — RUN ON YOUR LAPTOP
Terminal 1
python tracker/tracker.py
Terminal 2
python peer/chunk_manager.py
Terminal 3
python peer/uploader.py

Enter:

6000
Terminal 4
python peer/peer.py
STEP 6 — RUN ON FRIEND LAPTOP

Copy project folder to friend laptop.

On friend laptop only run:

Terminal
python peer/downloader.py

Friend will receive:

downloads/sample.txt
IMPORTANT

Both laptops MUST:

be on same Wi-Fi
use same tracker IP
use same port
allow firewall access

TEST CONNECTION FIRST

On friend laptop:

ping 192.168.1.5

If replies come:

connection works.