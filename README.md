# Port Scanner

A Python-based network port scanner that identifies open ports on target hosts. This project was built as part of the freeCodeCamp Information Security certification.

## Features

- Scan specific port ranges on target hosts
- Support for both IP addresses and hostnames
- Verbose output with service identification
- Error handling for invalid targets and port ranges

## Usage

```python
import port_scanner

# Basic scan
open_ports = port_scanner.get_open_ports("scanme.nmap.org", [20, 80])
print("Open ports:", open_ports)

# Verbose scan with service names
result = port_scanner.get_open_ports("scanme.nmap.org", [20, 80], True)
print(result)
```

## Example Output

```
Open ports for scanme.nmap.org (45.33.32.156)
PORT     SERVICE
22       ssh
80       http
```

## Installation

No additional dependencies required - uses only Python's built-in `socket` library.

## Project Requirements

This project fulfills the requirements for the freeCodeCamp Port Scanner project:
- Scan ports on a target host
- Return a list of open ports
- Support verbose output with service names
- Handle both IP addresses and hostnames

Instructions for building this project can be found at https://www.freecodecamp.org/learn/information-security/information-security-projects/port-scanner
