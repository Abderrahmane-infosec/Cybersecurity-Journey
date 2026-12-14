# Week 11 - DHCP, DNS and Python

## 1. Overview

This project covers DHCP, DNS resolution, DNS record types, Wireshark packet analysis, and Python HTTP requests with JSON.

## 2. DNS Resolution Report

File: Week-11-DNS-Resolution-Journey.md

This report explains how a domain name is resolved into an IP address, from the browser's DNS lookup to the final response.

It also documents practical DNS packet analysis using Wireshark.

## 3. DNS Lookup Tool

File: dns_lookup.py

A Python command-line tool that queries DNS records using Google Public DNS over HTTPS (DoH).

### Supported DNS Records

- A
- AAAA
- MX
- TXT
- CNAME

### Requirements

- Python 3
- requests library

### Usage

Activate the virtual environment:

```bash
source ~/Python-Lab/cyber-env/bin/activate

```
### Navigate to the project directory

```bash
cd ~/Cybersecurity-Journey/Week-11-DHCP-DNS

```

### Run a DNS query

```bash
python dns_lookup.py example.com A

```

### Query MX records

```bash
python dns_lookup.py debian.org MX

```

### Display help

```bash
python dns_lookup.py --help

```

## 4. Testing

The script was tested successfully with all five supported DNS record types.

- A: IPv4 addresses.
- AAAA: IPv6 addresses.
- MX: Mail servers.
- TXT: Text records.
- CNAME: Domain aliases.

## 5. Conclusion

This week provided practical experience with DHCP configuration, DNS resolution, DNS record queries, Wireshark packet capture, and Python automation using Requests and JSON.

