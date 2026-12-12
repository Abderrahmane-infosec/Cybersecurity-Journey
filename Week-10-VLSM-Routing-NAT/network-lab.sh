#!/bin/bash

set -e

# Week 10 - VLSM, Routing and NAT Lab

ROUTER="router"
NET_A="net-a"
NET_B="net-b"
NET_C="net-c"
OUTSIDE="net-outside"
CREATED_NAMESPACES=()

ACTION="$1"

# Check root privileges
if [[ $EUID -ne 0 ]]; then
    echo "Please run this script with sudo."
    exit 1
fi

# Check action
if [[ "$ACTION" != "up" && "$ACTION" != "down" ]]; then
    echo "Usage: sudo $0 {up|down}"
    exit 1
fi

namespace_exists() {
    ip netns list | awk '{print $1}' | grep -Fxq "$1"
}

register_namespace() {
    CREATED_NAMESPACES+=("$1")
}

cleanup_on_error() {
    echo "[!] Build failed. Rolling back created resources..."

    trap - ERR

    for ns in "${CREATED_NAMESPACES[@]}"; do
        if namespace_exists "$ns"; then
            ip netns delete "$ns" || true
            echo "Removed namespace: $ns"
        fi
    done

    for iface in cab-a cab-ra cab-b cab-rb cab-c cab-rc wan out; do
        if ip link show "$iface" &>/dev/null; then
            ip link delete "$iface" || true
            echo "Removed interface: $iface"
        fi
    done
}

lab_down() {
    echo "[+] Removing Week 10 lab..."

    for ns in "$ROUTER" "$NET_A" "$NET_B" "$NET_C" "$OUTSIDE"; do
        if namespace_exists "$ns"; then
            ip netns delete "$ns"
            echo "Removed: $ns"
        else
            echo "Not found: $ns"
        fi
    done

    echo "[+] Lab removed."
}


lab_up() {
    echo "[+] Building Week 10 lab..."

    for iface in cab-a cab-ra cab-b cab-rb cab-c cab-rc wan out; do
        if ip link show "$iface" &>/dev/null; then
            echo "Error: Interface $iface already exists on the host."
            return 1
        fi
    done

    for ns in "$ROUTER" "$NET_A" "$NET_B" "$NET_C" "$OUTSIDE"; do
        if namespace_exists "$ns"; then
            echo "Error: Namespace $ns already exists."
            echo "Remove the existing lab first."
            return 1
        fi
    done

    trap cleanup_on_error ERR
    ip netns add "$ROUTER"
    register_namespace "$ROUTER"
    ip netns add "$NET_A"
    register_namespace "$NET_A"
    ip netns add "$NET_B"
    register_namespace "$NET_B"
    ip netns add "$NET_C"
    register_namespace "$NET_C"
    ip netns add "$OUTSIDE"
    register_namespace "$OUTSIDE"

    echo "[+] Namespaces created."
    # Create virtual Ethernet cables

    ip link add cab-a type veth peer name cab-ra
    ip link add cab-b type veth peer name cab-rb
    ip link add cab-c type veth peer name cab-rc
    ip link add wan type veth peer name out

    # Move interfaces into namespaces

    ip link set cab-a netns "$NET_A"
    ip link set cab-ra netns "$ROUTER"

    ip link set cab-b netns "$NET_B"
    ip link set cab-rb netns "$ROUTER"

    ip link set cab-c netns "$NET_C"
    ip link set cab-rc netns "$ROUTER"

    ip link set wan netns "$ROUTER"
    ip link set out netns "$OUTSIDE"

    echo "[+] Virtual cables created."

    # Enable loopback interfaces

    for ns in "$ROUTER" "$NET_A" "$NET_B" "$NET_C" "$OUTSIDE"; do
        ip -n "$ns" link set lo up
    done

    # Enable virtual Ethernet interfaces

    for iface in cab-ra cab-rb cab-rc wan; do
        ip -n "$ROUTER" link set "$iface" up
    done

    ip -n "$NET_A" link set cab-a up
    ip -n "$NET_B" link set cab-b up
    ip -n "$NET_C" link set cab-c up
    ip -n "$OUTSIDE" link set out up

    echo "[+] Network interfaces enabled."

    # Configure router IP addresses

    ip -n "$ROUTER" addr add 192.168.10.1/26 dev cab-ra
    ip -n "$ROUTER" addr add 192.168.10.65/27 dev cab-rb
    ip -n "$ROUTER" addr add 192.168.10.97/28 dev cab-rc
    ip -n "$ROUTER" addr add 203.0.113.1/24 dev wan

    # Configure internal networks

    ip -n "$NET_A" addr add 192.168.10.2/26 dev cab-a
    ip -n "$NET_B" addr add 192.168.10.66/27 dev cab-b
    ip -n "$NET_C" addr add 192.168.10.98/28 dev cab-c

    # Configure outside network

    ip -n "$OUTSIDE" addr add 203.0.113.2/24 dev out

    echo "[+] IP addresses configured."

    # Enable IPv4 forwarding on router

    ip netns exec "$ROUTER" sysctl -w net.ipv4.ip_forward=1

    # Configure default gateways

    ip -n "$NET_A" route add default via 192.168.10.1
    ip -n "$NET_B" route add default via 192.168.10.65
    ip -n "$NET_C" route add default via 192.168.10.97

    echo "[+] Routing configured."

    # Configure NAT inside router namespace

    ip netns exec "$ROUTER" /usr/sbin/nft add table ip nat

    ip netns exec "$ROUTER" /usr/sbin/nft add chain ip nat postrouting \
        '{ type nat hook postrouting priority srcnat; policy accept; }'

    ip netns exec "$ROUTER" /usr/sbin/nft add rule ip nat postrouting \
        ip saddr 192.168.10.0/24 oifname "wan" counter masquerade

    echo "[+] NAT configured."

    trap - ERR
}


case "$ACTION" in
    up)
        lab_up
        ;;
    down)
        lab_down
        ;;
esac
