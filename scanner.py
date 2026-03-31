import socket

# Common ports to scan
ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443]

target = input("Enter target IP or domain: ")

try:
    target_ip = socket.gethostbyname(target)
    print(f"\nScanning target: {target_ip}\n")
except:
    print("Invalid target")
    exit()

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    
    result = sock.connect_ex((target_ip, port))
    
    if result == 0:
        print(f"Port {port} is OPEN")
    
    sock.close()