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
Before running NetSentry, make sure you have:
- Python 3.10 or newer
- Nmap installed
- Kali Linux or another Linux environment capable of running Nmap
- A target system with network connectivity
- Permission to scan the target system
NetSentry uses Python's built-in libraries, so no additional Python packages need to be installed.

## Installation
Step 1: 
Install Python and Nmap
On Kali Linux, open a terminal and run:

*sudo apt update*

*sudo apt install python3 nmap -y*

Verify that both programs are installed:

*python3 --version*

*nmap --version*


Step 2: 
Download NetSentry
Clone the GitHub repository:
git clone https://github.com/YOUR-USERNAME/NetSentry.git
Replace YOUR-USERNAME with the GitHub account that owns the repository.

Navigate into the project directory:

*cd NetSentry*

Step 3: 
Verify the Project Files
Check that the Python script is present with the command:

*ls*

You should see:

netsentry.py

README.md

## Virtual Machine Network Setup
For the original testing environment, NetSentry was run using two virtual machines in Oracle VirtualBox.
- Kali Linux: Scanning machine running NetSentry.
- Ubuntu Linux: Target machine being scanned.
Both virtual machines should be connected to the same VirtualBox Host-Only Network.

To configure this:
1. Open Oracle VirtualBox.
2. Open the settings for your Kali Linux virtual machine.
3. Navigate to Network.
4. Enable a network adapter and select Host-Only Adapter.
5. Select the same host-only network for the Ubuntu virtual machine.
6. Start both virtual machines.
Find the Ubuntu IP Address
Open a terminal in Ubuntu and run:

*hostname -I*

Identify the IP address assigned to the host-only network.

You can also use:

*ip addr*

For example, the original testing environment used:
- Kali Linux: 192.168.56.105
- Ubuntu Linux: 192.168.56.104
  
Your IP addresses may be different depending on your VirtualBox configuration.

## Running NetSentry
Step 1: 
Open the Project Directory
On Kali Linux, open a terminal and navigate to the NetSentry directory:

*cd ~/NetSentry*

If you cloned the repository into a different location, navigate to that directory instead.

Step 2: 
Start the Application
Run the following command:

*python3 netsentry.py*

The NetSentry banner will appear, and the application will prompt you to enter a target IP address.

Step 3: 
Enter the target IP address when prompted.
<img width="1527" height="785" alt="image" src="https://github.com/user-attachments/assets/e2707a63-d80b-4fac-a580-967b0c30e2df" />

Example:
192.168.56.104
NetSentry will validate the IP address and begin an Nmap service detection scan using the -sV option.

The scan has a maximum timeout of 300 seconds.


Step 4: Review the Results

NetSentry will perform an Nmap service detection scan, display the results, and save a timestamped report in the reports directory.
<img width="1012" height="1067" alt="image" src="https://github.com/user-attachments/assets/93bfff22-a64a-4d8c-9e3e-2604d7f3abc6" />

## Generated Reports
After a scan completes, NetSentry automatically creates a reports directory if one does not already exist.

A timestamped text report is saved for each scan.
<img width="760" height="185" alt="image" src="https://github.com/user-attachments/assets/482c70a2-2937-4119-800b-50591b1f16f7" />

To view generated reports, run:

*ls reports*

To open a report:

*cat reports/REPORT_FILENAME.txt*

Replace REPORT_FILENAME.txt with the actual report filename.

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
