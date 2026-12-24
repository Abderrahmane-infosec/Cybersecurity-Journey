import argparse
import subprocess
from collections import Counter

def read_packets(pcap_file):
    result = subprocess.run(
        [
            "tshark",
            "-r", pcap_file,
            "-T", "fields",
            "-e", "ip.src",
            "-e", "ip.dst",
            "-e", "_ws.col.Protocol"
        ],
        capture_output=True,
        text=True,
        check=True
    )

    packets = []

    for line in result.stdout.splitlines():
        fields = line.split("\t")

        if len(fields) == 3:
            src, dst, protocol = fields
            packets.append((src, dst, protocol))

    return packets


def analyze_packets(packets):
    protocols = Counter()
    ip_addresses = Counter()

    for src, dst, protocol in packets:
        protocols[protocol] += 1

        if src:
            ip_addresses[src] += 1

        if dst:
            ip_addresses[dst] += 1

    return protocols, ip_addresses


def main():
    parser = argparse.ArgumentParser(
        description="Analyze a PCAP file using TShark"
    )

    parser.add_argument(
        "pcap_file",
        help="Path to the PCAP file"
    )

    args = parser.parse_args()

    try:
        packets = read_packets(args.pcap_file)
        if not packets:
            print("No packets found in the PCAP file.")
            return

    except subprocess.CalledProcessError:
        print("Error: TShark could not read the PCAP file.")
        return

    except FileNotFoundError:
        print("Error: TShark was not found.")
        return

    protocols, ip_addresses = analyze_packets(packets)

    print(f"Total packets: {len(packets)}")

    print("\nProtocols:")
    for protocol, count in protocols.most_common():
        print(f"  {protocol}: {count}")

    print("\nTop IP addresses:")
    for address, count in ip_addresses.most_common(5):
        print(f"  {address}: {count}")


if __name__ == "__main__":
    main()
