# Week 11 - DNS Resolution Journey

## 1. Introduction

DNS (Domain Name System) translates human-readable domain names into IP addresses.

For example, when a user visits www.example.com, the computer needs to know the server's IP address to establish a connection.

## 2. DNS Resolution Process

The DNS resolution process follows these steps:

1. The user enters a domain name in the web browser.
2. The browser checks its DNS cache.
3. If the address is not cached, the operating system requests DNS resolution.
4. The operating system sends a DNS query to the configured DNS resolver.
5. The DNS resolver checks its cache.
6. If necessary, the resolver contacts other DNS servers to find the answer.
7. The resolver sends the DNS response back to the client.
8. The browser uses the returned IP address to connect to the web server.
9. The browser sends an HTTP or HTTPS request and receives the website content.

## 3. DNS Query and Response

A DNS query is a request sent by a client asking for information about a domain name.

A DNS response contains the requested information, such as an IPv4 or IPv6 address.

Common DNS record types:

- A: Maps a domain name to an IPv4 address.
- AAAA: Maps a domain name to an IPv6 address.
- MX: Specifies mail servers.
- TXT: Stores text information.
- CNAME: Maps an alias to another domain name.

## 4. Practical Wireshark Analysis

During the practical lab, Wireshark was used to capture DNS traffic.

The capture showed two packets:

### DNS Query

- Source: 192.168.42.150
- Destination: 192.168.42.129
- Protocol: DNS
- Query: A record for example.com

### DNS Response

- Source: 192.168.42.129
- Destination: 192.168.42.150
- Protocol: DNS
- Returned IPv4 addresses:
  - 104.20.23.154
  - 172.66.147.243

The response arrived approximately 0.625 milliseconds after the query.

This confirmed that the Debian machine sent a DNS request to its configured DNS resolver and received the response successfully.

## 5. DNS and HTTP/HTTPS

DNS resolution does not download a website.

Its responsibility is to resolve a domain name into an IP address.

After receiving the IP address, the browser establishes a connection with the web server and sends an HTTP or HTTPS request to retrieve the website content.

## 6. Conclusion

In this lab, I learned how DNS translates domain names into IP addresses.

I also practiced querying different DNS record types using dig, examined DHCP configuration, and captured DNS queries and responses using Wireshark.

This practical exercise helped me understand how DNS works in a real network environment.
