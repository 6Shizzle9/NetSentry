# NetSentry
Network Security Assessment and Penetration Testing Tool

## Overview
NetSentry is a Python-based network security assessment tool that uses Nmap to identify open ports and running services on a target system. It processes scan results, assigns predefined security classifications, and generates timestamped reports.

 
## Features
- IP address validation
- Nmap network scanning
- Open TCP port detection
- Service and version identification
- Predefined security classifications (LOW, MEDIUM, HIGH, INFO)
- Security explanations and recommendations
- Automatic timestamped scan reports

## Technologies Used
- Python 3
- Nmap
- Kali Linux
- Oracle VirtualBox

## Requirements
- Python 3.10 or newer
- Nmap installed on the system
- A target system with network connectivity
- Permission to scan the target system

## Installation

1. Install Python 3 and Nmap.
2. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

3. Navigate into the project folder:

```bash
cd NetSentry
```

## Usage

Run the application:

```bash
python3 netsentry.py
```

Enter the target IP address when prompted.
<img width="1527" height="785" alt="image" src="https://github.com/user-attachments/assets/e2707a63-d80b-4fac-a580-967b0c30e2df" />

NetSentry will perform an Nmap service detection scan, display the results, and save a timestamped report in the `reports` directory.
<img width="1012" height="1067" alt="image" src="https://github.com/user-attachments/assets/93bfff22-a64a-4d8c-9e3e-2604d7f3abc6" />

## Service Classification Rules
During testing against the Ubuntu virtual machine, NetSentry identified the following services:

| Port | Service | Classification |
|---|---|---|
| 21 | FTP | MEDIUM |
| 22 | SSH | MEDIUM |
| 23 | Telnet | HIGH |
| 80 | HTTP | LOW |
| 443 | HTTPS | INFO |

These classifications are predefined indicators for further investigation and do not confirm the existence of vulnerabilities.

## Project Testing
NetSentry was developed and tested in a controlled virtual environment using Kali Linux as the scanning machine and Ubuntu as the target machine through VirtualBox host-only networking.

## Disclaimer
NetSentry is intended for educational purposes and authorized security testing only. Only scan systems you own or have explicit permission to assess.
