# Peer-to-Peer Distributed File Sharing System
Peer-to-Peer (P2P) distributed file sharing system built using Python sockets and multithreading. The project enables multiple peers to share files directly over a network using chunk-based parallel downloads with SHA-1 integrity verification.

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


How Two Friends Share Files Using the P2P File Sharing System

This project allows two computers connected to the same Wi-Fi network to share files directly using peer-to-peer communication.

System Architecture
Friend A Laptop  ←→  Tracker Server  ←→  Friend B Laptop

Friend A acts as:

Tracker Server
Uploader Peer

Friend B acts as:

Downloader Peer
STEP 1 — Connect Both Systems to Same Wi-Fi

Both laptops must be connected to:

✅ same Wi-Fi network
✅ same local network

STEP 2 — Friend A Finds Local IP Address

On Friend A laptop:

Run:

ipconfig

Find:

IPv4 Address

Example:

192.168.1.5

This IP will be used by Friend B.

STEP 3 — Friend A Adds File to Share

Place file inside:

shared/

Example:

shared/sample.txt
STEP 4 — Friend A Creates Chunks

Run:

python peer/chunk_manager.py

Output:

Created sample.txt.part0
Created sample.txt.part1
Hashes saved successfully
STEP 5 — Friend A Starts Tracker Server

Run:

python tracker/tracker.py

Output:

Tracker running on port 5000
STEP 6 — Friend A Starts Uploader Peer

Run:

python peer/uploader.py

Enter:

6000

Output:

Uploader running on port 6000
STEP 7 — Friend A Registers File With Tracker

Inside peer.py

Update:

TRACKER_IP = '192.168.1.5'

Run:

python peer/peer.py

Output:

Tracker response: {"status": "registered"}

Now the tracker knows which peer contains the file.

STEP 8 — Friend B Updates Downloader IP

On Friend B laptop:

Inside downloader.py

Replace:

peer_ip = '127.0.0.1'

with:

peer_ip = '192.168.1.5'

Also update inside peer.py:

TRACKER_IP = '192.168.1.5'
STEP 9 — Friend B Downloads File

Run:

python peer/downloader.py

Output:

Downloaded and verified sample.txt.part0
Downloaded and verified sample.txt.part1
Merged file saved as downloads/sample.txt
FINAL RESULT

Friend B receives:

downloads/sample.txt

with the complete original content.

How the Transfer Works Internally
1. Tracker stores peer information
2. Downloader asks tracker for available peers
3. Downloader connects to uploader directly
4. File chunks transfer using sockets
5. SHA-1 verifies integrity
6. Chunks merge into original file




   or 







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




How working happens ?
# How the Peer-to-Peer File Sharing System Works

This project works using a tracker-based peer-to-peer architecture inspired by torrent systems.

---

# Step 1 — File Preparation

Place the file inside the `shared/` folder.

Example:

```text id="zsrjlwm"
shared/sample.txt
```

Run chunk manager:

```bash id="bjlwm1"
python peer/chunk_manager.py
```

The system splits the file into chunks:

```text id="vjlwm2"
sample.txt.part0
sample.txt.part1
sample.txt.part2
```

Each chunk is hashed using SHA-1 and stored inside:

```text id="mjlwm3"
metadata/hashes.json
```

---

# Step 2 — Start Tracker Server

The tracker server stores:

* connected peers
* file locations
* peer IPs
* peer ports

Run tracker:

```bash id="qjlwm4"
python tracker/tracker.py
```

Example output:

```text id="njlwm5"
Tracker running on port 5000
```

---

# Step 3 — Start Uploader Peer

The uploader peer shares chunk files with other peers.

Run uploader:

```bash id="kjlwm6"
python peer/uploader.py
```

Enter port:

```text id="rjlwm7"
6000
```

Example output:

```text id="fjlwm8"
Uploader running on port 6000
```

---

# Step 4 — Register Peer With Tracker

The peer registers its available files with the tracker server.

Run:

```bash id="xjlwm9"
python peer/peer.py
```

Example output:

```text id="jjlwm10"
Tracker response: {"status": "registered"}
```

---

# Step 5 — Peer Discovery

Another peer requests:

```text id="yjlwm11"
Who has sample.txt?
```

Tracker returns peer information:

```json id="pjlwm12"
[
  {
    "ip": "192.168.1.5",
    "port": 6000
  }
]
```

---

# Step 6 — Download File Chunks

The downloader connects directly to peers using TCP sockets.

Run downloader:

```bash id="cjlwm13"
python peer/downloader.py
```

The downloader:

* downloads chunks in parallel
* verifies SHA-1 hashes
* merges chunks automatically

Example output:

```text id="sjlwm14"
Downloaded and verified sample.txt.part0
Downloaded and verified sample.txt.part1
Merged file saved as downloads/sample.txt
```

---

# Step 7 — Parallel Downloads

Chunks are downloaded simultaneously using multithreading.

Example:

```text id="hjlwm15"
Thread 1 → part0
Thread 2 → part1
Thread 3 → part2
```

This improves download speed and efficiency.

---

# Step 8 — SHA-1 Integrity Verification

Each downloaded chunk is verified using SHA-1 hashing.

If hash matches:

```text id="gjlwm16"
Chunk accepted
```

If hash mismatch occurs:

```text id="tjlwm17"
Chunk rejected
```

This ensures reliable file transfers.

---

# Step 9 — File Reconstruction

Downloaded chunks are:

* sorted correctly
* merged into original file
* temporary chunks deleted automatically

Final output:

```text id="bjlwm18"
downloads/sample.txt
```

---

# LAN-Based Peer-to-Peer Sharing

Multiple systems connected to the same Wi-Fi network can share files directly.

Example workflow:

```text id="wjlwm19"
Laptop A → Tracker + Uploader
Laptop B → Downloader
```

Update IP addresses:

```python id="qjlwm20"
TRACKER_IP = '192.168.1.5'
peer_ip = '192.168.1.5'
```

Now peers can share files over LAN.


This project demonstrates how torrent-style distributed file sharing systems work internally using real networking concepts and concurrent communication.
