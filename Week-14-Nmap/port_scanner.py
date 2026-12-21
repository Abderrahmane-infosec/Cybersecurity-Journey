import argparse
import socket
import ipaddress
from concurrent.futures import ThreadPoolExecutor

parser = argparse.ArgumentParser(description="Multithreaded TCP Port Scanner")

parser.add_argument(
    "--target",
    required=True,
    help="Target IPv4 address"
)

parser.add_argument(
    "--start-port",
    type=int,
    default=1,
    help="First port to scan"
)

parser.add_argument(
    "--end-port",
    type=int,
    default=1024,
    help="Last port to scan"
)

parser.add_argument(
    "--threads",
    type=int,
    default=10,
    help="Number of concurrent threads"
)

args = parser.parse_args()
target = args.target

start_port = args.start_port
end_port = args.end_port
threads = args.threads

if not (1 <= start_port <= 65535):
    print("Error: Invalid starting port.")
    exit(1)

if not (1 <= end_port <= 65535):
    print("Error: Invalid ending port.")
    exit(1)

if start_port > end_port:
    print("Error: Start port must be less than or equal to end port.")
    exit(1)

if threads < 1:
    print("Error: Threads must be at least 1.")
    exit(1)

try:
    ipaddress.IPv4Address(target)
except ipaddress.AddressValueError:
    print("Error: Invalid IPv4 address.")
    exit(1)

def scan_port(port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)

            result = sock.connect_ex((target, port))

            if result == 0:
                print(f"[OPEN] Port {port}")

    except OSError as error:
        print(f"[ERROR] Port {port}: {error}")

print(f"Scanning target: {target}")
print(f"Port range: {start_port}-{end_port}")
print(f"Threads: {threads}")

ports = range(start_port, end_port + 1)

with ThreadPoolExecutor(max_workers=threads) as executor:
    executor.map(scan_port, ports)

print(f"Scan completed: {end_port - start_port + 1} ports checked.")
