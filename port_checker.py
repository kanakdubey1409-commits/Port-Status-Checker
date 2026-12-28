import socket

ALLOWED_HOSTS = {"127.0.0.1", "localhost", "scanme.nmap.org"}


def check_port(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((host, port))
        s.close()

        if result == 0:
            print(f"Port {port}: Open")
        else:
            print(f"Port {port}: Closed")

    except socket.gaierror:
        print("Error: Host name could not be resolved.")
        return False
    except OSError as error:
        print(f"Connection error: {error}")

    return True


def main():
    host = input("Enter host (127.0.0.1 or scanme.nmap.org): ").strip()

    if host.lower() not in ALLOWED_HOSTS:
        print("Error: Only 127.0.0.1, localhost or scanme.nmap.org are allowed.")
        return

    ports = input("Enter port or range (example: 80 or 20-25): ")

    try:
        if "-" in ports:
            start, end = map(int, ports.split("-"))

            if end < start or end - start + 1 > 100:
                print("Error: Range must contain 1 to 100 ports.")
                return

            port_list = range(start, end + 1)
        else:
            port_list = [int(ports)]

        if any(port < 1 or port > 65535 for port in port_list):
            print("Error: Ports must be between 1 and 65535.")
            return

        for port in port_list:
            if not check_port(host, port):
                return

    except ValueError:
        print("Error: Enter a valid port or range.")


if __name__ == "__main__":
    main()
