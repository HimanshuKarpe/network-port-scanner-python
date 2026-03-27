import socket
import threading
import time

# ===================== INPUT =====================
target = input("Enter server IP/domain (or press Enter to scan network): ")
file_name = input("Enter file name to save results (e.g., result.txt): ")

# ===================== TIMER =====================
start_time = time.time()

# ===================== SERVICES =====================
services = {
    20: "FTP-Data", 21: "FTP", 22: "SSH", 23: "TELNET",
    25: "SMTP", 53: "DNS", 67: "DHCP", 68: "DHCP",
    69: "TFTP", 80: "HTTP", 110: "POP3", 119: "NNTP",
    123: "NTP", 137: "NetBIOS", 138: "NetBIOS", 139: "NetBIOS",
    143: "IMAP", 161: "SNMP", 179: "BGP", 194: "IRC",
    389: "LDAP", 443: "HTTPS", 445: "SMB", 465: "SMTPS",
    500: "ISAKMP", 514: "Syslog", 515: "LPD", 520: "RIP",
    587: "SMTP (Submission)", 636: "LDAPS",
    989: "FTPS", 990: "FTPS", 993: "IMAPS", 995: "POP3S",
    1433: "MSSQL", 1521: "Oracle DB", 2049: "NFS",
    2082: "cPanel", 2083: "cPanel SSL", 2181: "Zookeeper",
    2222: "DirectAdmin", 2483: "Oracle DB SSL", 2484: "Oracle DB SSL",
    3000: "Dev Server", 3306: "MySQL", 3389: "RDP",
    3690: "Subversion", 4444: "Metasploit", 4567: "Ruby Dev",
    5000: "Flask", 5432: "PostgreSQL", 5601: "Kibana",
    5672: "RabbitMQ", 5900: "VNC", 5985: "WinRM", 5986: "WinRM SSL",
    6379: "Redis", 6667: "IRC", 7001: "WebLogic", 7002: "WebLogic SSL",
    8000: "HTTP Alt", 8008: "HTTP Alt", 8080: "HTTP Proxy",
    8081: "HTTP Alt", 8443: "HTTPS Alt", 8888: "Jupyter",
    9000: "SonarQube", 9042: "Cassandra", 9092: "Kafka",
    9200: "Elasticsearch", 9418: "Git", 27017: "MongoDB"
}

# ===================== NETWORK SCANNER =====================
def scan_network():
    print("\nScanning local network...\n")

    base_ip = input("Enter base IP (e.g., 192.168.1.): ")

    if not base_ip.endswith("."):
        print("Invalid format. Use something like 192.168.1.")
        exit()

    active_ips = []

    def check_ip(ip):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)

            common_ports = [80, 443, 22]

            for port in common_ports:
                result = s.connect_ex((ip, port))
                if result == 0:
                    try:
                        hostname = socket.gethostbyaddr(ip)[0]
                    except:
                        hostname = "Unknown Device"

                    if ip.endswith(".1"):
                        device_type = "Router"
                    else:
                        device_type = "Device"

                    print(f"[+] {ip} ({hostname}) [{device_type}]")
                    active_ips.append(ip)
                    break

            s.close()

        except:
            pass

    threads = []
    for i in range(1, 255):
        ip = base_ip + str(i)
        t = threading.Thread(target=check_ip, args=(ip,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    return active_ips

# ===================== PORT SCANNER =====================
lock = threading.Lock()
open_ports = []

def scan_port(port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            service = services.get(port, "Unknown")
            with lock:
                print(f"[OPEN ] Port {port:<5} | Service: {service}")
                open_ports.append((port, service))

        s.close()

    except:
        pass

# ===================== MAIN LOGIC =====================

if target == "":
    active_ips = scan_network()

    if not active_ips:
        print("\nNo active devices found.")
        exit()

    print("\nActive Devices:")
    for i, ip in enumerate(active_ips):
        print(f"{i+1}. {ip}")

    choice = int(input("Select device to scan (number): "))
    target = active_ips[choice - 1]

# Validate target
try:
    socket.gethostbyname(target)
except:
    print("Invalid target. Exiting.")
    exit()

# ===================== SCAN =====================
print("\nSimple Port Scanner")
print(f"Scanning target: {target}")
print("-" * 40)

threads = []

for port in range(1, 101):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

# ===================== RESULTS =====================
print("\nScanning Completed")
print("-" * 40)

if open_ports:
    print("Open Ports:")
    for port, service in sorted(open_ports):
        print(f"[OPEN ] Port {port:<5} | Service: {service}")
else:
    print("No open ports found.")

# ===================== TIME =====================
end_time = time.time()

print("\nScan Summary")
print("-" * 40)
print(f"Total open ports: {len(open_ports)}")
print(f"Time taken: {end_time - start_time:.2f} seconds")

# ===================== SAVE FILE =====================
with open(file_name, "w") as file:
    file.write(f"Scan Results for {target}\n")
    file.write("-" * 40 + "\n\n")

    if open_ports:
        for port, service in sorted(open_ports):
            file.write(f"[OPEN ] Port {port:<5} | Service: {service}\n")
    else:
        file.write("No open ports found.\n")

    file.write("\nScan Summary\n")
    file.write("-" * 40 + "\n")
    file.write(f"Total open ports: {len(open_ports)}\n")
    file.write(f"Time taken: {end_time - start_time:.2f} seconds\n")

print(f"\nResults saved to {file_name} 📄")