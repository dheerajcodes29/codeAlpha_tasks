# Basic Network Sniffer

## Overview
This project is a Basic Network Sniffer developed using Python as part of the CodeAlpha Cyber Security Internship.

The tool captures network packets and displays useful information such as:
- Source IP Address
- Destination IP Address
- Protocol
- Packet Length
- Payload (if available)

## Features
- Captures live network packets
- Supports IPv4 packets
- Displays packet information in real time
- Clean and modular code structure
- Easy to understand and extend

## Technologies Used
- Python 3
- Scapy

## Project Structure

```
Basic-Network-Sniffer/
│
├── main.py
├── requirements.txt
├── README.md
├── core/
│   ├── capture.py
│   └── parser.py
└── utils/
    └── logger.py
```

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
sudo python3 main.py
```

## Sample Output

```
Source IP: 192.168.1.5
Destination IP: 142.250.183.78
Protocol: TCP
Packet Length: 74
```

## Internship

CodeAlpha Cyber Security Internship

## Author

Dheeraj Kumar