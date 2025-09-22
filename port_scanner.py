import socket
from common_ports import ports_and_services
import ipaddress
def is_valid_ip(ip_address):
    try:
        ipaddress.ip_address(ip_address)
        return True
    except ValueError:
        return False

def get_open_ports(target, port_range, verbose = False):
    open_ports = []
    # Check if the target is a string
    if isinstance(target, str):
        try:
            # Get the IP address of the target
            ip_address = socket.gethostbyname(target)
        except socket.gaierror:
            # If the target is not a valid hostname, return an error
            if is_valid_ip(target):
                return "Error: Invalid IP Address"
            else:
                return "Error: Invalid hostname"
    else:
        # If the target is not a string, return an error
        return "Error: Invalid hostname"

    # Check if the port range is a list
    if isinstance(port_range, list):
        # Check if the port range is valid
        for port in range(port_range[0], port_range[1] + 1):
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(5)
            if s.connect_ex((ip_address, port)):
                open_ports.append(port)
            s.close()
    else:
        # If the port range is not a list, return an error
        print("Error: Invalid port range")
        return

    if verbose:
        # Try to get hostname for verbose output
        try:
            hostname = socket.gethostbyaddr(ip_address)[0]
            result = f"Open ports for {hostname} ({ip_address})\n"
        except socket.herror: # If the hostname is not found, return the IP address
            result = f"Open ports for {ip_address}\n"
        
        result += "PORT     SERVICE\n"
        for port in open_ports:
            service = ports_and_services.get(port, 'unknown')
            result += f"{port:<8} {service}\n"
        
        return result.rstrip()  # Remove trailing newline

    return open_ports


# Test function
# result1 = get_open_ports("209.216.230.240", [440, 445])
# print(result1)
# print("--------------------------------")

# result2 = get_open_ports("209.216.230.240", [440, 445], True)
# print(result2)
# print("--------------------------------")

# result3 = get_open_ports("scanme.nmap.org", [20, 80], True)
# print(result3)
# print("--------------------------------")

# result4 = get_open_ports("999.999.999.999", [80, 85], True)  # Invalid IP address"
# print(result4)
# print("--------------------------------")

# result5 = get_open_ports("fdsfdfsf.com", [80, 85], True)  # Invalid hostname"    
# print(result5)
# print("--------------------------------")

# result6 = get_open_ports("192.168.999.1", [80, 85])  # Invalid hostname"
# print(result6)
# print("--------------------------------")
