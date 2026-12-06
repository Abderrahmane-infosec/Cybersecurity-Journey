def ip_to_binary(ip_address):
    octets = ip_address.split(".")
    if len(octets) != 4:
       raise ErrorValue("IPv4 adress must have four octets")
    binary_octets = []
    for octet in octets:
        number = int(octet)
        if number < 0 or number > 255:
           raise ValueError("IPv4 octets must be between 0 and 255")
        binary_octets.append(format(number, "08b"))
    return ".".join(binary_octets)

def binary_to_ip(binary_address):
    octets = binary_address.split(".")
    if len(octets) != 4:
       raise ValueError("Binary IPv4 address must have four octets")
    decimal_octets = []
    for octet in octets:
        if len(octet) != 8 or any(bit not in "01" for bit in octet):
           raise ValueError("Each octet must contain exactly 8 bits")
        decimal_octets.append(str(int(octet, 2)))
    return ".".join(decimal_octets)
