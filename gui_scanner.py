import socket
import threading
import time
import tkinter as tk
from tkinter import scrolledtext
from scapy.all import ARP, Ether, srp

# ================= SERVICES =================
services = {
    80: "HTTP",
    443: "HTTPS",
    22: "SSH",
    21: "FTP",
    3306: "MySQL",
    3389: "RDP",
    8000: "HTTP Alt"
}

# ================= GUI SETUP =================
root = tk.Tk()
root.title("Network & Port Scanner")
root.geometry("750x550")

# Configure grid
root.rowconfigure(0, weight=1)   # output expands
root.rowconfigure(1, weight=0)
root.rowconfigure(2, weight=0)
root.columnconfigure(0, weight=1)

# ================= OUTPUT =================
output = scrolledtext.ScrolledText(root)
output.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

def log(text):
    output.insert(tk.END, text + "\n")
    output.see(tk.END)

# ================= INPUT =================
frame = tk.Frame(root)
frame.grid(row=1, column=0, sticky="ew", padx=10)

frame.columnconfigure(0, weight=1)

label = tk.Label(frame, text="Enter IP / Domain OR Network (e.g., 192.168.0.1/24)")
label.grid(row=0, column=0, sticky="w")

entry = tk.Entry(frame)
entry.grid(row=1, column=0, sticky="ew", pady=5)

# ================= BUTTONS =================
button_frame = tk.Frame(root)
button_frame.grid(row=2, column=0, pady=10)

# ================= GLOBAL =================
active_ips = []

# ================= CLEAR =================
def clear_output():
    output.delete(1.0, tk.END)

# ================= ARP SCAN =================
# ================= ARP SCAN =================
def arp_scan():
    def run():
        network = entry.get()

        if "/" not in network:
            log("❌ Enter network like: 192.168.0.1/24")
            return

        start = time.time()

        log("\n========== ARP SCAN STARTED ==========\n")
        log(f"Network: {network}\n")

        try:
            arp_request = ARP(pdst=network)
            broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
            packet = broadcast / arp_request

            result = srp(packet, timeout=1, retry = 1, verbose=0)[0]

            device_count = 0

            log("Active Devices:\n")

            for sent, received in result:
                ip = received.psrc

                try:
                    hostname = socket.gethostbyaddr(ip)[0]
                except:
                    hostname = "Unknown"

                device_type = "Router" if ip.endswith(".1") else "Device"

                log(f"[+] {ip} ({hostname}) [{device_type}]")
                device_count += 1

            end = time.time()

            # ================= FINAL SUMMARY =================
            log("\n========== ARP SCAN COMPLETED ==========")
            log(f"Total devices found: {device_count}")
            log(f"Time taken: {end - start:.2f} seconds\n")

        except Exception as e:
            log(f"Error: {e}")

    threading.Thread(target=run).start()

# ================= PORT SCAN =================
def port_scan():
    def run():
        target = entry.get()

        if target == "":
            log("❌ Enter IP or domain")
            return

        start = time.time()
        log(f"\n🔍 Scanning {target}...\n")

        open_ports = []
        lock = threading.Lock()

        def scan(port):
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(1)

                result = s.connect_ex((target, port))

                if result == 0:
                    service = services.get(port, "Unknown")
                    with lock:
                        log(f"[OPEN ] Port {port:<5} | Service: {service}")
                        open_ports.append(port)

                s.close()

            except:
                pass

        threads = []

        for port in range(1, 3001):
            t = threading.Thread(target=scan, args=(port,))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        end = time.time()

        log("\n✅ Scan Complete")
        log(f"Open Ports: {open_ports}")
        log(f"Time taken: {end - start:.2f} seconds\n")

    threading.Thread(target=run).start()

# ================= BUTTONS =================
btn1 = tk.Button(button_frame, text="Scan Ports", command=port_scan, width=18)
btn1.grid(row=0, column=0, padx=10)

btn2 = tk.Button(button_frame, text="ARP Scan Network", command=arp_scan, width=18)
btn2.grid(row=0, column=1, padx=10)

btn3 = tk.Button(button_frame, text="Clear Output", command=clear_output, width=18)
btn3.grid(row=1, column=0, columnspan=2, pady=5)

# ================= RUN =================
root.mainloop()