# Week 09 – CIDR Subnetting and Python Network Calculator

## 1. Learning Objectives

- Understand CIDR notation and IPv4 subnetting.
- Practice manual subnet calculations.
- Verify subnet calculations using ipcalc.
- Learn Python Lists and Dictionaries.
- Use the Python ipaddress module.
- Build a Python subnet calculator.

---

## 2. CIDR and Subnetting Practice

- Completed 30 manual subnetting exercises covering network boundaries, broadcast addresses, usable host ranges, and subnet sizes.
- Verified calculations using ipcalc.

### Verified Examples

| Network | Network Address | First Host | Last Host | Broadcast | Total |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 192.168.1.10/26 | 192.168.1.0 | 192.168.1.1 | 192.168.1.62 | 192.168.1.63 | 64 |
| 192.168.1.140/27 | 192.168.1.128 | 192.168.1.129 | 192.168.1.158 | 192.168.1.159 | 32 |
| 10.0.0.0/24 | 10.0.0.0 | 10.0.0.1 | 10.0.0.254 | 10.0.0.255 | 256 |

---

## 3. Python Lists and Dictionaries

*Practiced:*

- Creating and accessing Lists.
- Adding and removing List elements.
- Iterating through Lists using loops.
- Creating Dictionaries with key-value pairs.
- Accessing and adding Dictionary entries.
- Organizing network information in nested Dictionaries.

---

## 4. Python ipaddress Module

*Used the following features:*

- ipaddress.IPv4Network()
- network.network_address
- network.broadcast_address
- network.num_addresses
- network.prefixlen
- network.netmask

*Also practiced:*

- strict=False for calculating the network address from a host address and prefix.
- Extracting the first and last usable addresses.
- Handling invalid IPv4 addresses and prefixes.
- Handling special /31 and /32 networks.

---

## 5. Project: IPv4 Subnet Calculator

- *File:* subnet_calculator.py

The script accepts an IPv4 address with CIDR notation and calculates:

- Network Address
- Broadcast Address
- First Usable IP
- Last Usable IP
- Total Addresses

    **Note:** It also handles `/31` and `/32` without displaying a traditional broadcast address.



---

## 6. Testing and Verification

*Tested the script with:*

- 192.168.1.10/26
- 192.168.1.140/27
- 10.0.0.0/24
- 192.168.1.0/31
- 192.168.1.10/32

- Compared the results with ipcalc and confirmed that the calculations matched.
- Invalid inputs such as 192.168.1.300/24 were rejected by Python's ipaddress module.

---

## 7. Outcome

Completed the CIDR subnetting practice, learned Python Lists and Dictionaries, explored the ipaddress module, and developed a working IPv4 subnet calculator.

---

*Environment Details:*
- *Environment:* Debian 13 XFCE
- *Python Version:* 3.13.5
- *Additional Tool:* ipcalc
