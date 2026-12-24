# Week 15 - Wireshark and PCAP Analysis

## 1. Overview

This week focused on network traffic analysis using Wireshark and TShark.

The practical work included:

- Capturing ICMP, TCP, HTTP, and DNS traffic.
- Analyzing PCAP files using Wireshark.
- Applying display filters in TShark.
- Inspecting TCP connections and protocol conversations.
- Following TCP and HTTP streams.
- Extracting packet information from PCAP files.
- Building a Python tool to summarize network traffic.

## 2. Tools and Environment

- Operating System: Debian 13 XFCE
- Wireshark: 4.4.19
- TShark: 4.4.19
- tcpdump: 4.99.5
- Python: 3.13.5



### Main Tools

- **Wireshark:** Graphical network protocol analyzer.
- **TShark:** Command-line network protocol analyzer.
- **Python:** Used to build a PCAP analysis tool.

## 3. Practical Labs

### 3.1 ICMP Analysis

- Captured ICMP traffic on the loopback interface.
- Generated traffic using ping.
- Identified Echo Request and Echo Reply packets.
- Applied filters using icmp.type.
- Analyzed protocol hierarchy and IP conversations.

### 3.2 TCP Analysis

- Captured a local TCP connection on port 5000.
- Inspected the TCP three-way handshake.
- Identified SYN, SYN-ACK, ACK, PSH, and FIN flags.
- Used Follow TCP Stream to inspect exchanged messages.

### 3.3 HTTP Analysis

- Started a local Python HTTP server on port 8000.
- Captured HTTP request and response traffic.
- Used Follow HTTP Stream to inspect HTTP messages.
- Identified the HTTP GET request and 200 OK response.

### 3.4 DNS Analysis

- Captured DNS queries and responses.
- Identified the DNS client and DNS server IP addresses.
- Extracted DNS query names and A records using TShark.

## 4. Python PCAP Analyzer

### 4.1 Overview

The `pcap_analyzer.py` tool analyzes PCAP files using TShark.

It extracts packet information and generates a summary of network traffic.

### 4.2 Features

- Reads PCAP files using TShark.
- Counts total packets.
- Identifies network protocols.
- Uses TShark's protocol dissection to classify each packet by its highest recognized protocol.
- Counts source and destination IP address occurrences.
- Displays the five most frequent IP addresses.
- Handles invalid PCAP files and missing TShark installations.
- Handles PCAP files with no matching packets.

### 4.3 Technologies

- Python 3
- argparse
- subprocess
- collections.Counter
- TShark

### 4.4 Usage

Run the analyzer with a PCAP file:

```bash
python3 pcap_analyzer.py capture.pcap
```

Examples:

```bash
python3 pcap_analyzer.py ~/icmp-lab.pcap
python3 pcap_analyzer.py ~/tcp-lab.pcap
python3 pcap_analyzer.py ~/http-lab.pcap
python3 pcap_analyzer.py ~/dns-lab.pcap
```

### 4.5 Examples Output

```
Total packets: 8

Protocols:
  ICMP: 8

Top IP addresses:
  127.0.0.1: 16
```

**Note:** IP address counts represent source and destination occurrences, not unique devices or unique packets.

## 5. Key Learning Outcomes

- Understanding packet capture and analysis.
- Distinguishing between ICMP, TCP, HTTP, and DNS traffic.
- Understanding TCP connection establishment and termination.
- Using Wireshark display filters.
- Inspecting network conversations with Follow Stream.
- Analyzing PCAP files from the terminal using TShark.
- Automating basic PCAP analysis with Python.

## 6. Conclusion

This week provided practical experience in network traffic analysis.

The Python PCAP Analyzer successfully processed ICMP, TCP, HTTP, and DNS captures and generated useful traffic summaries.

The project demonstrates the use of TShark and Python to automate basic network analysis.
