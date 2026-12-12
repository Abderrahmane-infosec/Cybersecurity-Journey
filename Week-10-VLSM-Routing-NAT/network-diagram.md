# Week 10 - Network Diagram

## Network Topology

```mermaid
flowchart LR
    A["Network A<br/>192.168.10.0/26<br/>Host: 192.168.10.2"]
    B["Network B<br/>192.168.10.64/27<br/>Host: 192.168.10.66"]
    C["Network C<br/>192.168.10.96/28<br/>Host: 192.168.10.98"]

    R["Router<br/>Routing + NAT"]

    O["Outside Network<br/>203.0.113.0/24<br/>Host: 203.0.113.2"]

    A <-->|"192.168.10.1/26"| R
    B <-->|"192.168.10.65/27"| R
    C <-->|"192.168.10.97/28"| R
    R <-->|"203.0.113.1/24"| O
```

## Network Interfaces

| Namespace | Interface | IP Address |
|---|---|---|
| net-a | cab-a | 192.168.10.2/26 |
| router | cab-ra | 192.168.10.1/26 |
| net-b | cab-b | 192.168.10.66/27 |
| router | cab-rb | 192.168.10.65/27 |
| net-c | cab-c | 192.168.10.98/28 |
| router | cab-rc | 192.168.10.97/28 |
| router | wan | 203.0.113.1/24 |
| net-outside | out | 203.0.113.2/24 |

## Default Gateways

- Network A: 192.168.10.1
- Network B: 192.168.10.65
- Network C: 192.168.10.97

## NAT

The router uses nftables masquerading for traffic originating from:

192.168.10.0/24

Outgoing interface: wan.
