import socket
import threading
from concurrent.futures import ThreadPoolExecutor
from termcolor import colored
from datetime import datetime

# ---------------- CONFIG ---------------- #
TIMEOUT = 0.5
THREADS = 100
RESULT_FILE = "scan_results.txt"

# ---------------------------------------- #

def log_result(text):
    with open(RESULT_FILE, "a") as f:
        f.write(text + "\n")

def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(TIMEOUT)
        result = sock.connect_ex((target, port))

        if result == 0:
            try:
                banner = sock.recv(1024).decode().strip()
                output = f"[+] {target}:{port} OPEN | {banner}"
            except:
                output = f"[+] {target}:{port} OPEN | No Banner"

            print(colored(output, "green"))
            log_result(output)

        sock.close()
    except:
        pass

def scan_target(target, ports):
    print(colored(f"\n[*] Starting Scan on {target}", "cyan"))
    print(colored(f"[*] Scan Started at {datetime.now()}", "yellow"))

    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        for port in range(1, ports + 1):
            executor.submit(scan_port, target, port)

def main():
    targets = input("[*] Enter Target(s) (comma separated): ")
    ports = int(input("[*] Enter Number of Ports to Scan: "))

    print(colored("\n[*] Scan in progress...\n", "yellow"))

    if "," in targets:
        for target in targets.split(","):
            scan_target(target.strip(), ports)
    else:
        scan_target(targets.strip(), ports)

    print(colored("\n[✓] Scan Completed!", "cyan"))
    print(colored(f"[✓] Results saved in {RESULT_FILE}", "cyan"))

if __name__ == "__main__":

    main()
