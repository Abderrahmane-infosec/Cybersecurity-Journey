import ipaddress

# Ask the user for an IPv4 network
user_input = input("Enter an IPv4 network (example: 192.168.1.10/26): ")

# Convert the input into a network object
network = ipaddress.IPv4Network(user_input, strict=False)

# Calculate network information
network_address = network.network_address
if network.prefixlen <= 30:
    broadcast_address = network.broadcast_address
else:
    broadcast_address = "N/A (No traditional broadcast)"
total_addresses = network.num_addresses

# Calculate usable IP range
if total_addresses > 2:
    first_usable = network[1]
    last_usable = network[-2]
elif total_addresses == 2:
    first_usable = network[0]
    last_usable = network[-1]
else:
    first_usable = network[0]
    last_usable = network[0]

# Display the results
print("\n--- Network Information ---")
print("Network Address:", network_address)
print("Broadcast Address:", broadcast_address)
print("First Usable IP:", first_usable)
print("Last Usable IP:", last_usable)
print("Total Addresses:", total_addresses)
