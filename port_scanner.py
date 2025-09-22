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

    if isinstance(target, str):
        if is_valid_ip(target):
            ip_address = target
        else:
            try:
                ip_address = socket.gethostbyname(target)
            except socket.gaierror:
                if '.' in target and len(target.split('.')) == 4:
                    return "Error: Invalid IP address"
                else:
                    return "Error: Invalid hostname"
    else:
        return "Error: Invalid hostname"

    if isinstance(port_range, list):
        # loop through the port range and check if the port is open
        for port in range(port_range[0], port_range[1] + 1):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(3)
                result = s.connect_ex((ip_address, port))
                if result == 0:
                    open_ports.append(port)
                s.close()
            except Exception as e:
                s.close()
                continue
    else:
        print("Error: Invalid port range")
        return

    if verbose:
        try:
            hostname = socket.gethostbyaddr(ip_address)[0]
            result = f"Open ports for {hostname} ({ip_address})\n"
        except socket.herror: 
            # return the IP address if the hostname is not found
            result = f"Open ports for {ip_address}\n"
        
        result += "PORT     SERVICE\n"
        for port in open_ports:
            service = ports_and_services.get(port, 'unknown')
            result += f"{port:<8} {service}\n"
        
        return result.rstrip()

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

# result7 = get_open_ports("209.216.230.240", [440, 445], False)
# print(result7)
# print("--------------------------------")
