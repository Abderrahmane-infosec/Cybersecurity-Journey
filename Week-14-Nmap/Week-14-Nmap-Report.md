# Week 14 - Nmap and Network Scanning

## 1. Overview

This week focused on learning network scanning and host discovery using Nmap.

The practical work included:

- Host discovery and ICMP scanning.
- TCP Connect and SYN scans.
- UDP scanning.
- NULL, FIN, and Xmas scans.
- Service and version detection.
- Nmap Scripting Engine (NSE).
- Firewall evasion techniques.
- Practical scanning in an authorized TryHackMe lab.
- Developing a multithreaded TCP port scanner using Python.

The main objective was to understand how Nmap discovers hosts, identifies open ports and services, and helps assess network exposure.

## 2. Host Discovery

Host discovery is used to determine whether a target host is reachable before performing a port scan.

During the practical lab, an ICMP ping test was performed:

```bash
ping -c 4 10.128.167.0
```

Result:

- 4 packets transmitted.
- 0 packets received.
- 100% packet loss.

This result showed that the target did not respond to ICMP echo requests.

A scan using `-Pn` was then performed to skip host discovery and treat the target as online.

This demonstrated that a host may not respond to ping requests while still having accessible network services.

## 3. TCP Scanning

Nmap supports different TCP scanning techniques.

### 3.1 TCP SYN Scan

The SYN scan uses the `-sS` option.

It sends TCP SYN packets and analyzes the responses without completing the full TCP three-way handshake.

During the practical lab, the following command was used:

```bash
nmap -Pn -sS -p 1-5000 10.128.167.0
```

The scan identified the following open ports:

| Port | Service |
|---|---|
| 21/tcp | FTP |
| 53/tcp | DNS |
| 80/tcp | HTTP |
| 135/tcp | MSRPC |
| 3389/tcp | RDP |

Port 4995 was reported as filtered with no response.

### 3.2 TCP Connect Scan

The TCP Connect scan uses the `-sT` option.

It performs a full TCP connection using the operating system's networking API.

This scan is useful when SYN scanning is unavailable or when a complete TCP connection is required.

## 4. UDP and Stealth Scanning

### 4.1 UDP Scan

The UDP scan uses the `-sU` option.

It is used to discover UDP services.

UDP scanning can be slower than TCP scanning because some UDP services do not respond to probes, making it difficult to determine their state.

### 4.2 NULL, FIN, and Xmas Scans

Nmap provides several TCP scan types:

- `-sN`: NULL scan, sends TCP packets without setting flags.
- `-sF`: FIN scan, sends packets with the FIN flag.
- `-sX`: Xmas scan, sends packets with FIN, PSH, and URG flags.

During the practical lab, the following Xmas scan was performed:

```bash
nmap -Pn -sX -p 1-999 10.128.167.0
```

Result:

- 999 ports were reported as open|filtered.
- Nmap received no response from the scanned ports.
- The open|filtered state means Nmap could not determine whether the ports were open or blocked by a firewall.

## 5. Service and Version Detection

Nmap can identify the services and their versions running on open ports.

The `-sV` option enables service and version detection.

This information helps understand which network services are exposed and may help identify outdated or vulnerable software.

Example command:

```bash
nmap -sV -p 22,80 127.0.0.1
```

This command checks the SSH and HTTP ports on the local machine and attempts to identify their service versions.

Service detection provides more detailed information than a basic port scan.

## 6. Nmap Scripting Engine (NSE)

The Nmap Scripting Engine (NSE) extends Nmap's functionality through scripts written in Lua.

NSE scripts can be used for:

- Service discovery.
- Vulnerability detection.
- Authentication testing.
- Network information gathering.

During the practical lab, the `ftp-anon` script was used to check anonymous FTP access:

```bash
nmap -Pn -p 21 --script ftp-anon 10.128.167.0
```

Results:

- Anonymous FTP login was allowed.
- Nmap received FTP response code 230.
- Directory listing timed out.

This demonstrated that anonymous authentication was enabled, although the directory listing could not be retrieved.

NSE scripts can be searched and inspected in:
`/usr/share/nmap/scripts/`

The `--script-help` option can also provide information about available scripts.

## 7. Firewall Evasion Techniques

Nmap provides options that can change how scan traffic is sent and how targets are treated.

Some important options include:

- `-Pn`: Skips host discovery and treats the target as online.
- `-f`: Fragments packets.
- `--mtu`: Sets a custom packet fragmentation size.
- `--scan-delay`: Adds a delay between probes.
- `--badsum`: Sends packets with invalid checksums.
- `--data-length`: Adds random data to packets.



These options help demonstrate how firewalls and network filtering can affect scan results.

They were studied in the TryHackMe Nmap lab in an authorized environment.

## 8. Python Multithreaded Port Scanner

A TCP port scanner was developed using Python.

The script uses the following modules:

- `socket`: Creates TCP connections and checks port availability.
- `argparse`: Handles command-line arguments.
- `ipaddress`: Validates IPv4 addresses.
- `ThreadPoolExecutor`: Performs concurrent port scanning.

The scanner supports:

- Target IPv4 address.
- Custom starting and ending ports.
- Configurable number of threads.
- Input validation.
- Connection timeout handling.

Example:

```bash
python3 port_scanner.py --target 127.0.0.1 --start-port 20 --end-port 25 --threads 3
```

The scanner was tested against the local loopback address.

It successfully identified open TCP ports and rejected invalid input values.

## 9. Conclusion

During this week, I gained practical experience with Nmap and network scanning techniques.

I learned how to:

- Discover hosts and understand ICMP responses.
- Perform different TCP and UDP scans.
- Identify open, filtered, and open|filtered ports.
- Detect services and versions.
- Use NSE scripts to gather service information.
- Understand how firewalls affect scan results.
- Develop a multithreaded TCP port scanner using Python.

The practical exercises improved my understanding of network reconnaissance and port scanning.

All practical scans were performed in authorized lab environments.
