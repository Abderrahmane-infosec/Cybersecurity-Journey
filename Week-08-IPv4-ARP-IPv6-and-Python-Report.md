# Week 08 – IPv4, MAC, ARP, IPv6 and Python

## 1. Networking Fundamentals

### IPv4 Addresses
- Learned the structure of IPv4 addresses.
- Identified the four octets in an IPv4 address.
- Practiced converting decimal numbers to 8-bit binary and back.

### MAC Addresses
- Learned the role of MAC addresses at the data link layer.
- Identified the MAC address of the network interface.

### ARP
- Learned how ARP maps IPv4 addresses to MAC addresses.
- Inspected the neighbor table using ip neigh.
- Identified the gateway's IPv4 and MAC address.

### IPv6
- Inspected IPv6 addresses using ip -6.
- Identified the IPv6 link-local address.
- Learned the meaning of /64 and scope link.

## 2. Python Fundamentals

### Functions
- Created functions using def.
- Practiced parameters and arguments.
- Learned the difference between print() and return.

### File Operations
- Created and wrote text files using open().
- Read file contents using read mode (r).
- Added new content using append mode (a).
- Used with open() to manage files.

### Modules
- Imported built-in modules such as math and random.
- Created and imported a custom module (my_tools.py).

### Virtual Environments
- Installed python3.13-venv.
- Created a virtual environment using python3 -m venv.
- Activated and deactivated the environment.
- Verified the Python interpreter inside the virtual environment.

## 3. Practical Project – IP Converter

Created a Python script named ip_converter.py.

### Features
- Converts a complete IPv4 address from decimal to 32-bit binary.
- Converts a 32-bit binary IPv4 address back to decimal.
- Validates that IPv4 addresses contain exactly four octets.
- Checks that decimal octets are between 0 and 255.
- Validates that binary octets contain exactly 8 bits and only 0 or 1.

### Test Results

*Decimal to Binary*

Input:
192.168.1.10

Output:
11000000.10101000.00000001.00001010

*Binary to Decimal*

Input:
11000000.10101000.00000001.00001010

Output:
192.168.1.10

*Invalid IPv4 Test*

Input:
192.168.1.300

Result: Rejected with ValueError.

*Invalid Binary Test*

Result: Rejected with ValueError.

## 4. Tools and Environment
- Operating System: Debian 13 XFCE
- Python: 3.13.5
- Editor: nano
- Terminal networking tools: ip addr, ip link, ip neigh, ip -6

## 5. Week 08 Outcome
Completed the planned networking and Python practice, and built a working IPv4-to-binary and binary-to-IPv4 conversion script.
