import socket

PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', PORT))

print("Listening for broadcast messages...\n")

while True:
    data, addr = sock.recvfrom(1024)

    print(f"\nMessage from {addr[0]}: {data.decode()}")