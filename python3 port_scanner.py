import socket

# Function to scan ports
def scan_ports(target):
    print(f"Scanning target: {target}")
    print("Checking ports...")

    # Scan ports 1–100
    for port in range(1, 101):
        print(f"Checking port {port}...", end="\r")

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target, port))

        if result == 0:
            print(f"\n✅ Port {port} is OPEN")

        s.close()

    print("\nScan complete.")

# Run program
if __name__ == "__main__":
    target = input("Enter IP address (e.g., 127.0.0.1): ")
    scan_ports(target)
