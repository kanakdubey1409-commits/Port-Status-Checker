# Port-Status-Checker
# Port Status Checker

## Description
A Python program that checks whether TCP ports are open or closed on an authorized host.

## Features
1. Checks TCP port status.
2. Uses Python socket module.
3. Uses a 1-second timeout.
4. Supports a single port or port range.
5. Supports a maximum of 100 ports.
6. Handles invalid hostnames.
7. Displays Open or Closed status.

## How to Run

1. Install Python 3.
2. Save the program as `port_checker.py`.
3. Open terminal in the project folder.
4. Run:

python port_checker.py

5. Enter the host and port number.

## Sample Output

Enter host: 127.0.0.1
Enter port: 8000

Port 8000: Open

After stopping the web server:

Port 8000: Closed

## Testing Port 8000

First, start a local web server:

python -m http.server 8000

Run the port checker in another terminal.

Enter:
- Host: 127.0.0.1
- Port: 8000

Expected result:

Port 8000: Open

Stop the web server using Ctrl+C and run the checker again.

Expected result:

Port 8000: Closed

## Common Port Numbers

| Port | Normal Usage |
|---|---|
| 22 | SSH (Secure Shell) |
| 80 | HTTP (Web traffic) |
| 443 | HTTPS (Secure web traffic) |
| 8000 | Common development web server |

## Permission and Safety Note

This tool must only be used on systems you own or have explicit permission to test.

The program is restricted to:
- 127.0.0.1
- localhost
- scanme.nmap.org

Never scan systems without authorization.

## Conclusion

The Port Status Checker demonstrates basic TCP networking
using Python sockets and helps identify whether a port is
accepting TCP connections.
