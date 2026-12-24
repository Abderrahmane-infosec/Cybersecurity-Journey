# Week 15 - Network Traffic Analysis Report

## 1. Introduction

This report documents practical network traffic analysis using Wireshark and TShark on Debian 13 XFCE.

The experiments focused on capturing, inspecting, filtering, and analyzing network packets across different protocols.

A Python-based PCAP analyzer was also developed to automate basic traffic summarization.

## 2. Objectives

- Understand packet capture and network traffic analysis.
- Analyze ICMP, TCP, HTTP, and DNS packets.
- Understand TCP connection establishment and termination.
- Inspect application-layer communication using Follow Stream.
- Use TShark to extract and summarize packet information.
- Develop a Python tool to analyze PCAP files.

## 3. ICMP Traffic Analysis

### 3.1 Capture Environment

ICMP traffic was generated using the ping command against the loopback address:

```bash
ping -c 4 127.0.0.1
```

The capture was performed on the loopback interface using TShark.

### 3.2 Results

The capture contained 8 packets:

- 4 ICMP Echo Request packets (Type 8).
- 4 ICMP Echo Reply packets (Type 0).

Both source and destination addresses were `127.0.0.1`

### 3.3 Display Filters

The following filters were used:

```text
icmp.type == 8
icmp.type == 0
```

These filters separated request packets from reply packets.

### 3.4 Analysis

The results confirmed successful communication through the loopback interface.

The ICMP sequence numbers were inspected in Wireshark, and matching request and reply packets were identified.

The protocol hierarchy showed that all 8 captured packets were ICMP packets carried over IPv4.

## 4. TCP Traffic Analysis

### 4.1 Capture Environment

A local TCP server and client were used to generate traffic on:

```text
127.0.0.1:5000
```

The capture was performed using TShark with the following capture filter:

```text
tcp port 5000
```

### 4.2 TCP Connection Establishment

The captured packets showed the TCP three-way handshake:

1. SYN: The client initiated the connection.
2. SYN-ACK: The server acknowledged the request.
3. ACK: The client confirmed the connection.

### 4.3 Data Exchange

The client sent:

```text
Hello From TCP Client!
```

The server responded:

```text
Message received!
```

The `PSH` and `ACK` flags were observed during data transmission.

### 4.4 Connection Termination

The capture also showed FIN and ACK flags, indicating an orderly TCP connection termination.

### 4.5 Analysis

The capture contained 10 TCP packets exchanged between the local client and server.

Wireshark's Follow TCP Stream feature was used to reconstruct the application data exchanged during the connection.

## 5. HTTP Traffic Analysis

### 5.1 Capture Environment

A local Python HTTP server was started on:

```text
127.0.0.1:8000
```

TShark captured the traffic using the filter:

```text
tcp port 8000
```

### 5.2 HTTP Request

Wireshark's Follow HTTP Stream feature revealed the following request:

```http
GET / HTTP/1.1
Host: 127.0.0.1:8000
```

### 5.3 HTTP Response

The server returned:

```http
HTTP/1.0 200 OK
Content-type: text/html; charset=utf-8
Content-Length: 2403
```

The status code `200 OK` indicated that the request was successfully processed.

### 5.4 Analysis

The capture contained 12 packets:

- 10 packets classified as TCP.
- 2 packets classified as HTTP.

The HTTP stream demonstrated that ordinary HTTP traffic is transmitted without encryption, making its application-layer contents readable in a packet capture.

This differs from HTTPS, which uses TLS to protect application data in transit.

## 6. DNS Traffic Analysis

### 6.1 Capture Environment

DNS traffic was captured on the USB tethering network interface.

The DNS query was generated using:

```bash
dig +tries=1 +time=2 A example.com
```

The capture filter was:

```text
udp port 53
```

### 6.2 DNS Query

The Debian system sent a DNS query to:

```text
192.168.42.129
```

The queried domain was:

```text
exampe.com
```

The requested record type was A (IPv4 address)

### 6.3 DNS Response 

The DNS server responded with two IPv4 addresses:

```text
104.20.23.154
172.66.147.243
```

The response was successfully matched to the original query.

### 6.4 Analysis

The capture contained 2 DNS packets:

- 1 DNS query from the Debian system.
- 1 DNS response from the DNS server.

The source and destination addresses were identified using TShark.

The DNS query name, query type, and returned A records were extracted using:

```bash
tshark -r dns-lab.pcap -T fields \
-e ip.src -e ip.dst -e dns.qry.name \
-e dns.qry.type -e dns.a
```

This experiment demonstrated how DNS translates domain names into IP addresses.

## 7. Python PCAP Analyzer

### 7.1 Implementation

A Python tool named `pcap_analyzer.py` was developed to automate basic PCAP analysis.

The tool uses the `subprocess` module to execute TShark and extract:

- Source IP addresses.
- Destination IP addresses.
- Protocol names.

The `Counter` class from `collections` is used to count protocols and IP address occurrences.

The `argparse` module handles command-line arguments.

### 7.2 Testing Results

The tool was tested against four PCAP files:

| PCAP File | Total Packets | Detected Protocols |
|---|---:|---|
| icmp-lab.pcap | 8 | ICMP |
| tcp-lab.pcap | 10 | TCP |
| http-lab.pcap | 12 | TCP, HTTP |
| dns-lab.pcap | 2 | DNS |

### 7.3 Error Handling

The tool was also tested with a nonexistent PCAP file.

It displayed:

```text id="o8b2cm"
Error: TShark could not read the PCAP file.
```

The program also handles missing TShark installations and PCAP files with no matching packets.

### 7.4 Results

The Python tool successfully processed all four test captures and generated summaries containing packet counts, protocol counts, and the five most frequent IP addresses.

## 8. Key Learning Outcomes

During this week, I learned how to:

- Capture network traffic using TShark.
- Analyze ICMP, TCP, HTTP, and DNS packets.
- Understand TCP connection establishment and termination.
- Inspect application-layer data using Follow Stream.
- Apply capture filters and display filters.
- Extract packet fields using TShark.
- Analyze PCAP files from the command line.
- Automate traffic analysis using Python.

## 9. Conclusion

This week provided practical experience in network traffic analysis using Wireshark and TShark.

The experiments demonstrated how different protocols appear in packet captures and how their communication can be inspected and analyzed.

The development of `pcap_analyzer.py` provided an opportunity to apply Python programming to a practical cybersecurity task.

All four test captures were successfully analyzed, and the tool produced the expected summaries.

The work completed during this week established a foundation for more advanced network traffic analysis and security monitoring.
