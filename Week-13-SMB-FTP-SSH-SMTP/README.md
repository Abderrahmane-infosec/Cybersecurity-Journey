# Week 13 - SMB, FTP, SSH and SMTP Security

## 1. Overview

This week focused on understanding common network protocols and their security characteristics.

The practical lab included:

- Installing and configuring OpenSSH Server.
- Generating an Ed25519 SSH key pair.
- Testing public-key authentication locally.
- Capturing HTTP and SSH traffic using tcpdump.
- Comparing encrypted and unencrypted network traffic.

## 2. Network Protocols

### 2.1 SMB (Server Message Block)

SMB is a network protocol used to share files, folders, and printers between devices.

- Common port: TCP 445.
- Used mainly in local networks.
- Modern SMB versions support security features such as message signing and encryption.
- Older versions such as SMB1 have known security weaknesses.



### 2.2 FTP (File Transfer Protocol)

FTP is used to transfer files between a client and a server.

- Common control port: TCP 21.
- Traditional FTP does not encrypt credentials or transferred data.
- FTPS adds TLS protection.
- SFTP transfers files securely over SSH and is different from traditional FTP.



### 2.3 SSH (Secure Shell)

SSH provides secure remote access to computers and servers.

- Default port: TCP 22.
- Encrypts the communication between client and server.
- Supports password and public-key authentication.
- Protects data confidentiality and integrity.



### 2.4 SMTP (Simple Mail Transfer Protocol)

SMTP is used to send email messages between clients and mail servers, and between mail servers.

Common ports:

- TCP 25: Mail transfer between servers.
- TCP 587: Mail submission, commonly using STARTTLS.
- TCP 465: Mail submission over implicit TLS.


## 3. SSH Server and Public-Key Authentication

OpenSSH Server was installed and started successfully on Debian 13.

The SSH service was verified using systemctl.

### SSH Key Generation

An Ed25519 key pair was generated using:

```bash
ssh-keygen -t ed25519
```

The key pair contains:

1. Private key: ~/.ssh/id_ed25519
2. Public key: ~/.ssh/id_ed25519.pub

- The public key was added to: ~/.ssh/authorized_keys

- The file permissions were configured using: chmod 600 ~/.ssh/authorized_keys

### Authentication Test

A local SSH connection was established using:

```bash
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no abdou@127.0.0.1
```

- The authentication succeeded without using the Linux account password.

- This confirmed that public-key authentication was working correctly.

- The private key remained on the client and was never transmitted to the server.

## 4. Network Traffic Analysis

The practical experiment compared unencrypted HTTP traffic with encrypted SSH traffic.

### 4.1 HTTP Server

A test directory and an HTML file were created:

```bash
mkdir -p /tmp/week13-http-lab
echo "This is an unencrypted HTTP test message." > /tmp/week13-http-lab/index.html
```

A local HTTP server was started using:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

The server was accessed using curl:

```bash
curl http://127.0.0.1:8000/
```

### 4.2 Packet Capture

tcpdump was used to capture HTTP and SSH traffic on the loopback interface:

```bash
sudo tcpdump -i lo -nn -s 0 -w /tmp/week13-capture.pcap 'tcp port 8000 or tcp port 22'
```

The capture completed with:

- 225 packets captured.
- 450 packets received by filter.
- 0 packets dropped by kernel.

### 4.3 HTTP Traffic Inspection 

The HTTP packets were inspected using:

```bash
sudo tcpdump -nn -A -r /tmp/week13-capture.pcap 'tcp port 8000'
```

The captured traffic revealed:

- HTTP request method: GET.
- HTTP headers such as Host and User-Agent.
- HTTP response status: 200 OK.
- The complete test message in readable text.

This demonstrated that traditional HTTP does not encrypt the transmitted data.

### 4.4 SSH Traffic Inspection

The SSH packets were inspected using:

```bash
sudo tcpdump -nn -A -r /tmp/week13-capture.pcap 'tcp port 22'
```

The captured traffic showed:

- Source and destination IP addresses.
- TCP port numbers.
- Packet sizes and timing.
- Unreadable encrypted payload after the SSH encryption was established.
- The SSH session content could not be read directly from the packet capture.
- The initial SSH identification banner was visible before encryption started.

### 4.5 HTTP vs SSH Comparison

| Feature | HTTP | SSH |
|---|---|---|
| Encryption | No | Yes |
| IP addresses | Visible | Visible |
| Port numbers | Visible | Visible |
| Application data | Readable | Encrypted after negotiation |
| Payload content | Readable | Encrypted |

## Week 13 Summary

During this week, I learned about SMB, FTP, SSH, and SMTP and their security characteristics.

I successfully configured an SSH server, generated an Ed25519 key pair, and tested public-key authentication.

I also captured and analyzed HTTP and SSH traffic using tcpdump.

The experiment demonstrated why encryption is important for protecting network communications.
