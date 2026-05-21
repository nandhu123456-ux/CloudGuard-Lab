import socket

website = "google.com"
port = 80

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

result = sock.connect_ex((website, port))

if result == 0:
    print(f"Connection successful to {website}:{port}")
else:
    print(f"Connection failed to {website}:{port}")

sock.close()