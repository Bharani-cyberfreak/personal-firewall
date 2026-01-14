import datetime

BLOCKED_IPS = ["192.168.1.100"]
BLOCKED_PORTS = [23, 445]

def log_event(message):
    with open("firewall.log", "a") as log:
        log.write(f"{datetime.datetime.now()} - {message}\n")

def check_connection(ip, port):
    if ip in BLOCKED_IPS:
        log_event(f"BLOCKED IP: {ip}")
        return False

    if port in BLOCKED_PORTS:
        log_event(f"BLOCKED PORT: {port}")
        return False

    log_event(f"ALLOWED: {ip}:{port}")
    return True

def start_firewall():
    print("Personal Firewall Started")
    print("Type 'exit' to stop")

    while True:
        ip = input("Enter IP address: ")
        if ip.lower() == "exit":
            break

        port_input = input("Enter Port number: ")
        if port_input.lower() == "exit":
            break

        try:
            port = int(port_input)
        except ValueError:
            print("Invalid port")
            continue

        if check_connection(ip, port):
            print("Connection ALLOWED\n")
        else:
            print("Connection BLOCKED\n")

if __name__ == "__main__":
    start_firewall()
