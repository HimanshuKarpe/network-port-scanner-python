# 🔍 Network & Port Scanner (Python)

A Python-based tool that performs network scanning and port scanning using ARP and TCP protocols, with a user-friendly GUI.

---

## 🚀 Features

- 🌐 ARP-based network scanning (detect active devices)
- 🔓 TCP port scanning (detect open ports)
- ⚡ Multithreading for faster scanning
- 🖥️ GUI using Tkinter
- ⏱️ Displays scan time and results clearly

---

## 🛠️ Technologies Used

- Python
- socket (TCP connections)
- threading (parallel execution)
- tkinter (GUI)
- scapy (ARP scanning)
- Npcap (required for ARP on Windows)

---

## ▶️ How to Run

### 1. Install dependencies
```bash
pip install scapy

2. Install Npcap (Windows only)

Download and install from:
https://npcap.com/#download

Make sure to enable:

Install Npcap in WinPcap API-compatible mode

3. Run the application
   python gui_scanner.py

🧪 How It Works
User enters:
IP address (e.g., 192.168.0.1)
OR network range (e.g., 192.168.0.1/24)
ARP Scan:
Detects all active devices on the network
Port Scan:
Scans ports (1–1000) using TCP sockets
Identifies open ports and services

Results:
Displayed in GUI with timing and summary
📊 Example Output
ARP Scan → Shows active devices with IP and hostname
Port Scan → Shows open ports and services

⚠️ Limitations
1. Some devices may not respond to ARP requests
2. Firewalls may block port scanning
3. Device type detection is approximate
4. Full port scanning may take more time

🚀 Future Improvements
1. MAC vendor detection
2. Export scan results to file
3. Improved GUI design
4. Add scan mode selection (fast/full)

👨‍💻 Author

Himanshu Karpe

---

# ✅ You’re good to go