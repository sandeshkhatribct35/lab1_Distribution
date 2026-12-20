# Lab 1 — Sockets (TCP/UDP) and RPC (Java RMI)

**Name:** Sandesh Khatri
**Roll No:** 35
**Subject:** Distributed Systems
**Lab:** 1

## Objectives

- Build a multi-threaded TCP server and client in Python.
- Build a UDP server and client in Python.
- Build a simple remote procedure call using Java RMI.

## Technologies Used

- Python 3 (socket, threading modules)
- Java JDK (RMI)
- Git / GitHub

## Project Structure

```
lab1_Distribution/
├── README.md
├── TCP/
│   ├── server.py
│   └── client.py
├── UDP/
│   ├── udp_server.py
│   └── udp_client.py
├── RMI/
│   ├── Hello.java
│   ├── HelloImpl.java
│   ├── RmiServer.java
│   └── RmiClient.java
├── logs/              # captured terminal output from actual runs
├── screenshots/
│   ├── TCP/
│   ├── UDP/
│   └── RMI/
└── report/
    └── Lab_1_Report.pdf
```

## Requirements

- Python 3
- Java JDK (17 or later; tested with JDK 21)
- A terminal

## Part A: Multi-threaded TCP Server

Terminal 1:
```bash
cd TCP
python3 server.py
```

Terminal 2:
```bash
cd TCP
python3 client.py A
```

Terminal 3:
```bash
cd TCP
python3 client.py B
```

**Expected output (client):**
```
Reply: HELLO FROM A
Reply: DISTRIBUTED SYSTEMS
```

**Expected output (server):**
```
TCP server waiting on port 5000
Connected: ('127.0.0.1', <port>)
Connected: ('127.0.0.1', <port>)
Closed: ('127.0.0.1', <port>)
Closed: ('127.0.0.1', <port>)
```

Each client connection is handled by its own thread, so multiple clients are served at the same time.

## Part B: UDP Server and Client

Terminal 1:
```bash
cd UDP
python3 udp_server.py
```

Terminal 2:
```bash
cd UDP
python3 udp_client.py
```

**Expected output (client):**
```
Reply: HELLO UDP
```

**Expected output (server):**
```
UDP server waiting on port 6000
Got hello udp from ('127.0.0.1', <port>)
```

## Part C: RPC Using Java RMI

```bash
cd RMI
javac *.java
```

Terminal 1:
```bash
java RmiServer
```

Terminal 2:
```bash
java RmiClient
```

**Expected output (server):** `RMI server ready`
**Expected output (client):** `5 + 3 = 8`

## Report

The full practical report, including theory, code, screenshots, discussion, conclusion and the lab sheet's questions and answers, is at [report/Lab_1_Report.pdf](report/Lab_1_Report.pdf).

## Notes

All three experiments were executed and verified on Ubuntu Linux; actual terminal output is saved under `logs/` and matches the lab sheet's expected output exactly.
