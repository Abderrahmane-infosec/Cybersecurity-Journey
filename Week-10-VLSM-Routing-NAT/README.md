# Week 10 - VLSM, Routing and NAT Lab

## Overview

This project builds an isolated virtual network lab using Linux network namespaces, veth interfaces, routing, and nftables NAT.

The lab contains three internal networks connected through a router and one outside network.

## Network Configuration

| Network | Subnet | Router IP | Host IP |
|---|---|---|---|
| A | 192.168.10.0/26 | 192.168.10.1 | 192.168.10.2 |
| B | 192.168.10.64/27 | 192.168.10.65 | 192.168.10.66 |
| C | 192.168.10.96/28 | 192.168.10.97 | 192.168.10.98 |
| Outside | 203.0.113.0/24 | 203.0.113.1 | 203.0.113.2 |

## Lab Components

- **Network namespaces:** Isolate the router and network hosts.
- **Veth interfaces:** Connect the namespaces using virtual Ethernet links.
- **Routing:** Allow communication between the three internal networks.
- **IP forwarding:** Enable packet forwarding inside the router.
- **nftables NAT:** Translate source addresses for traffic going to the outside network.

## Usage

### Build the lab

```bash
sudo bash network-lab.sh up

```
### Remove the lab

```bash
sudo bash network-lab.sh down

```
## Verification and Tests

The following tests were completed successfully:

- Network A to Network B: Successful.
- Network A to Network C: Successful.
- Network A to Outside: Successful.
- Network B to Outside: Successful.
- Network C to Outside: Successful.
- NAT rule verification using nftables counters: Successful.
- Lab teardown using the down action: Successful.

All ping tests completed with 0% packet loss.

## Network Diagram

See [network-diagram.md](network-diagram.md) for the complete network topology, interfaces, IP addresses, and default gateways.

## Main Script

The network-lab.sh script supports two actions:

- up: Build the complete lab.
- down: Remove the lab resources.

The script also includes basic error handling and cleanup of resources created during a failed build.

