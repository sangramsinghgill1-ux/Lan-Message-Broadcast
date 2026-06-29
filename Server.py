import socket

BROADCAST_IP = '10.255.251.255'
PORT = 5000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

print("Broadcast Sender Started")

while True:
    message = input("Enter message (type 'exit' to quit): ")

    if message.lower() == 'exit':
        break

    sock.sendto(message.encode(), (BROADCAST_IP, PORT))
    print("Message Broadcasted!")

sock.close()