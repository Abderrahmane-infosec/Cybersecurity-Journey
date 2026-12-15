# Week 12 - HTTP, HTTPS and TLS

## Overview

This week focused on understanding HTTP, HTTPS, and TLS.

The practical exercises included inspecting HTTP requests and responses using curl, examining TLS certificates and handshakes using OpenSSL, and building a simple TCP client-server application using Python sockets.
Abderrahmane

## 1. HTTP Fundamentals

HTTP (Hypertext Transfer Protocol) is an application-layer protocol used for communication between clients and web servers.

### HTTP Request

A client sends an HTTP request to a server. A request contains:

- Method: Defines the requested action, such as GET or POST.
- URL: Identifies the requested resource.
- Headers: Provide additional information about the request.
- Body: Contains data sent to the server, when needed.

### HTTP Response

The server sends an HTTP response containing:

- Status Code: Indicates the result of the request.
- Headers: Provide information about the response.
- Body: Contains the requested content or an error message.

### Important HTTP Concepts

- Cookies: Allow websites to store information in the browser and send it back with matching requests.
- Set-Cookie: A response header instructing the browser to store a cookie.
- Cookie: A request header used by the browser to send applicable cookies to the server.
- Status Codes: Examples include 200 (OK), 301 (Redirect), and 404 (Not Found).
Abderrahmane

## 2. HTTPS and TLS

HTTPS is the secure version of HTTP. It uses TLS (Transport Layer Security) to protect communication between the client and the server.

TLS provides three main security properties:

- Confidentiality: Protects data from being read by unauthorized parties.
- Integrity: Helps detect unauthorized modification of transmitted data.
- Authentication: Helps verify the server's identity through its digital certificate.

### TLS Handshake

During a simplified TLS 1.3 handshake:

1. Client Hello: The client sends supported TLS versions and cryptographic options.
2. Server Hello: The server selects compatible settings.
3. Certificate: The server provides its digital certificate to prove its identity.
4. Key Exchange: Both sides establish shared secret material and derive session keys.
5. Finished: Both sides verify the handshake.
6. Encrypted Communication: HTTP data is exchanged securely using the session keys.
Abderrahmane

## 3. Inspecting HTTP with curl

The curl tool was used to inspect HTTP responses and examine the communication with a web server.

### Checking HTTP Response Headers

Command:

```bash
curl -I https://example.com

```

### The command displayed HTTP response headers, including

1. HTTP status code: 200 OK.
2. Content-Type: The type of returned content.
3. Server: Information about the web server.
4. Date: The response date.
5. Cache information: Indicates whether the response was served from a cache.

### Inspecting Connection Verbosely

```bash
curl -v https://example.com -o /dev/null

```

The verbose output helped observe:

1. DNS resolution.
2. Connection attempts using IPv6 and IPv4.
3. TLS handshake messages.
4. Certificate verification.
5. Negotiated TLS version and cipher suite.
6. HTTP request and response details.

The system could resolve IPv6 addresses, but IPv6 connectivity was unavailable. The connection succeeded using IPv4.

The server negotiated TLS 1.3 and HTTP/2, and certificate verification succeeded.

## 4. Inspecting TLS with OpenSSL

The OpenSSL tool was used to inspect the TLS connection and examine the server's digital certificate.

Command:

```bash
openssl s_client -connect example.com:443 -servername example.com

```
The command established a TLS connection and displayed detailed information.

### Important Observations

1. Protocol: TLS 1.3.
2. Cipher: TLS_AES_256_GCM_SHA384.
3. Key Exchange Group: X25519MLKEM768.
4. Certificate Subject: CN=example.com.
5. Certificate Verification: OK.
6. Verify Return Code: 0 (ok).

### What I Learned

1. The server presents a digital certificate to establish its identity.
2. The client verifies the certificate.
3. TLS 1.3 establishes session keys to protect communication.
4. The cipher suite identifies the cryptographic algorithms used to protect the connection.

## 5. Python TCP Client-Server Application

Python's socket module was used to build a simple TCP client-server application.

### TCP Server

The server:

1. Creates a TCP socket using AF_INET and SOCK_STREAM.
2. Binds to the local address 127.0.0.1 and port 5000.
3. Listens for incoming connections.
4. Accepts a client connection.
5. Receives and decodes the client's message.
6. Sends a response back to the client.
7. Closes the connection.

### TCP Client

The client:

1. Creates a TCP socket.
2. Connects to the server at 127.0.0.1:5000.
3. Encodes and sends a message.
4. Receives and decodes the server's response.
5. Closes the connection.

### Test Results

Server output:

```text
Server listening on 127.0.0.1:5000
Connected by ('127.0.0.1', 47340)
Client: Hello From TCP Client!

```

Client output:

```text
Connected to server!
Server: Message received!

```

### What I Learned
1. TCP provides reliable, connection-oriented communication.
2. The server waits for incoming connections using listen() and accept().
3. The client initiates the connection using connect().
4. The operating system automatically assigns an available temporary port to the client.
5. The server uses port 5000, while the client used temporary port 47340 during this test.
6. The encode() and decode() methods convert between strings and bytes.

## 6. Week 12 Summary

During this week, I learned how HTTP and HTTPS communication works and how TLS protects data exchanged between clients and servers.

I gained practical experience with:

- Inspecting HTTP requests and responses using curl.
- Examining TLS handshakes and certificates using OpenSSL.
- Understanding TLS 1.3 and its security properties.
- Building and testing a simple TCP client-server application using Python sockets.

### Week 12 Deliverables

- HTTP, HTTPS, and TLS practical notes.
- TLS handshake explanation.
- Python TCP server: tcp_server.py.
- Python TCP client: tcp_client.py.
- Successful TCP client-server communication test.
