# Week 07 — Network Request Journey

## 1. Environment
- OS: Debian 13 XFCE
- Browser: Firefox ESR
- Network connection: USB Tethering
- Local IP: 192.168.42.19
- Default Gateway: 192.168.42.129
- Network Interface: enx927895eda1e6

## 2. OSI Model

| Layer | Name | Main Function | Examples |
|---|---|---|---|
| 7 | Application | Network services | HTTP, HTTPS, DNS |
| 6 | Presentation | Data formatting and encryption | TLS, Encoding |
| 5 | Session | Session management | Session control |
| 4 | Transport | End-to-end transport | TCP, UDP |
| 3 | Network | IP addressing and routing | IPv4, IPv6 |
| 2 | Data Link | Local network frames and MAC | Ethernet |
| 1 | Physical | Transmitting bits | Cables, Signals |

## 3. TCP/IP Model

| TCP/IP Layer | Corresponding OSI Layers |
|---|---|
| Application | 7, 6, 5 |
| Transport | 4 |
| Internet | 3 |
| Network Access | 2, 1 |

## 4. Data Encapsulation

During transmission, data passes through these stages:

1. Application Data
2. TCP Segment
3. IP Packet
4. Data Link Frame
5. Physical Bits

At the receiving device, the reverse process is called Decapsulation.

## 5. Network Configuration

Command:
```ip route```

Observed output:

Default Gateway: 192.168.42.129
Local IP: 192.168.42.19
Interface: enx927895eda1e6
Network: 192.168.42.0/24

## 6. DNS Resolution

Command:
```getent ahostsv4 cloudflare.com```

Observed IPv4 addresses:

104.16.133.229
104.16.132.229

DNS translates domain names into IP addresses

## 7. Routing Decision

Command:
```ip route get 104.16.133.229```

The system selected:

Gateway: 192.168.42.129
Interface: enx927895eda1e6
Source IP: 192.168.42.19

The selected destination address may differ between requests because DNS can return multiple addresses.

## 8. Monitoring TCP Connections

Command:
```sudo ss -tnp```

Observed connection example:

Process: firefox-esr
PID: 3547
Local IP: 192.168.42.19
Remote IP: 104.16.80.73
Remote Port: 443
State: ESTAB

Port 443 is commonly used for HTTPS.

## 9. HTTP Response Analysis

Command:
```curl -I https://cloudflare.com```

Observed response:

```HTTP/2 301
location: https://www.cloudflare.com/
server: cloudflare```

The HTTP 301 status indicates a permanent redirect.

Following the redirect:
```curl -IL https://cloudflare.com```

Observed responses:

HTTP/2 301 — Permanent Redirect
HTTP/2 103 — Early Hints
HTTP/2 200 — OK

The final response confirms a successful request.

## 10. Important Security Headers

Strict-Transport-Security: Enforces HTTPS policy.
Content-Security-Policy: Restricts permitted content sources.
X-Content-Type-Options: Prevents MIME type sniffing.
X-Frame-Options: Controls framing by other websites.
Permissions-Policy: Restricts access to browser features.

## 11. HTTP Request Journey

Simplified request flow:

1. Firefox requests cloudflare.com.
2. DNS resolves the domain into an IP address.
3. Linux selects a route using its routing table.
4. TCP establishes a connection to the remote server.
5. TLS secures the connection.
6. HTTP sends the request.
7. The server responds with HTTP status and headers.
8. The client follows the redirect to www.cloudflare.com.
9. The final server returns HTTP 200 OK.

## 12. Conclusion

During Week 07, I learned how network communication works through OSI and TCP/IP models.

I practiced Linux network inspection tools, observed real TCP connections, examined DNS resolution, studied routing decisions, and analyzed HTTP responses and security headers.

This practical work helped me connect theoretical networking concepts with real network traffic
