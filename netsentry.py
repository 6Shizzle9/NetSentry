import subprocess
import re
import ipaddress
import sys
import io
from pathlib import Path
from datetime import datetime
from contextlib import redirect_stdout

BANNER = "=" * 50

SERVICE_RULES = {
    21: {
        "risk": "MEDIUM",
        "name": "FTP",
        "explanation": "Standard FTP may transmit credentials and data without encryption.",
        "recommendation": "Prefer SFTP or FTPS, disable anonymous access when unnecessary, and restrict access."
    },
    22: {
        "risk": "MEDIUM",
        "name": "SSH",
        "explanation": "SSH provides remote administration, which may be a target for unauthorized login attempts.",
        "recommendation": "Restrict access to trusted systems, use strong authentication, and keep SSH updated."
    },
    23: {
        "risk": "HIGH",
        "name": "Telnet",
        "explanation": "Standard Telnet does not encrypt login credentials or session traffic.",
        "recommendation": "Disable Telnet and use SSH for remote administration."
    },
    80: {
        "risk": "LOW",
        "name": "HTTP",
        "explanation": "HTTP traffic is not encrypted in transit. Risk depends on the data and environment.",
        "recommendation": "Use HTTPS when transmitting sensitive information and redirect HTTP requests when appropriate."
    },
    443: {
        "risk": "INFO",
        "name": "HTTPS",
        "explanation": "HTTPS provides encrypted web traffic, but the service's configuration has not been verified.",
        "recommendation": "Verify certificate validity, TLS configuration, and software updates."
    },
    3306: {
        "risk": "HIGH",
        "name": "MySQL",
        "explanation": "An exposed database service may be targeted for unauthorized access.",
        "recommendation": "Restrict database access to trusted systems and require strong authentication."
    },
    3389: {
        "risk": "HIGH",
        "name": "RDP",
        "explanation": "Exposed Remote Desktop services increase the risk of unauthorized remote access.",
        "recommendation": "Restrict RDP to trusted systems or a VPN, enforce strong authentication, and keep it updated."
    }
}


def scan_target(target):
    """Run Nmap service detection against a validated IP address."""

    print(f"\n[+] Scanning {target}...")
    print("[+] Service detection enabled. Please wait.\n")

    try:
        result = subprocess.run(
            ["nmap", "-sV", target],
            capture_output=True,
            text=True,
            timeout=300
        )

    except FileNotFoundError:
        print("[!] Nmap was not found. Install it before running NetSentry.")
        sys.exit(1)

    except subprocess.TimeoutExpired:
        print("[!] Scan timed out after 300 seconds.")
        sys.exit(1)

    if result.returncode != 0:
        print("[!] Nmap scan failed.")
        if result.stderr:
            print(result.stderr.strip())
        sys.exit(1)

    return result.stdout


def parse_open_ports(output):
    """Extract open TCP ports, service names, and version details."""

    pattern = r"^(\d+)/tcp[ \t]+open[ \t]+(\S+)(?:[ \t]+(.*))?$"
    matches = re.findall(pattern, output, re.MULTILINE)

    ports = []

    for port, service, version in matches:
        ports.append({
            "port": int(port),
            "service": service,
            "version": version.strip()
        })

    return ports


def display_results(target, output, ports):
    """Display scan results and preliminary security findings."""

    print(BANNER)
    print("                 SCAN RESULTS")
    print(BANNER)

    if "Host is up" in output:
        print(f"Target: {target}")
        print("Status: HOST UP")
    else:
        print(f"Target: {target}")
        print("Status: UNKNOWN (Nmap did not confirm host status)")

    print("\nOPEN TCP PORTS")
    print("-" * 50)

    if not ports:
        print("No open TCP ports detected.")
    else:
        for item in ports:
            version = f" - {item['version']}" if item["version"] else ""
            print(
                f"{item['port']}/tcp  "
                f"{item['service']}{version}"
            )

    print("\nSECURITY FINDINGS")
    print("-" * 50)

    if not ports:
        print("No open TCP ports were detected.")
        print("This does not prove that the host is secure.")

    findings_count = 0

    for item in ports:
        port = item["port"]
        service = item["service"]

        rule = SERVICE_RULES.get(port)

        if rule:
            findings_count += 1
            print(f"\n[{rule['risk']}] {rule['name']} detected on port {port}")
            print(f"Explanation: {rule['explanation']}")
            print(f"Recommendation: {rule['recommendation']}")
        else:
            print(f"\n[INFO] Service detected: {service} on port {port}")
            print("Explanation: This service requires further assessment.")
            print("Recommendation: Confirm that the service is needed and restrict access appropriately.")

    print("\n" + BANNER)
    print("                 SCAN SUMMARY")
    print(BANNER)
    print(f"Target: {target}")
    print(f"Open TCP ports: {len(ports)}")
    print(f"Ports with predefined assessments: {findings_count}")
    print("Note: Findings are preliminary; open ports alone do not prove vulnerabilities.")
    print("Scan complete.")



def main():
    print(BANNER)
    print("          NETSENTRY SECURITY SCANNER")
    print(BANNER)

    target = input("Enter target IP address: ").strip()

    # Accept IP addresses only.
    try:
        ipaddress.ip_address(target)
    except ValueError:
        print("[!] Invalid IP address. Enter a valid IPv4 or IPv6 address.")
        sys.exit(1)

    output = scan_target(target)
    ports = parse_open_ports(output)

    # Capture the displayed results so they can also be saved.
    report_buffer = io.StringIO()

    with redirect_stdout(report_buffer):
        display_results(target, output, ports)

    results = report_buffer.getvalue()

    # Add date and time to the report.
    scan_time = datetime.now()
    timestamp = scan_time.strftime("%Y-%m-%d %H:%M:%S")

    report = (
        "NETSENTRY SECURITY SCAN REPORT\n"
        f"Scan date and time: {timestamp}\n"
        f"Target IP: {target}\n\n"
        f"{results}"
    )

    # Display results in the terminal.
    print(report)

    # Create reports folder if it does not exist.
    reports_folder = Path("reports")
    reports_folder.mkdir(exist_ok=True)

    # Create a unique filename for each scan.
    filename_time = scan_time.strftime("%Y%m%d_%H%M%S")
    report_file = reports_folder / f"NetSentry_{target}_{filename_time}.txt"

    # Save the report.
    report_file.write_text(report, encoding="utf-8")

    print(f"\n[+] Report saved successfully: {report_file}")


if __name__ == "__main__":
    main()
