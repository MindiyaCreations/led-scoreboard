import socket
import sys

HOST, PORT = "10.0.0.1", 80

final = bytearray()
for i in range (0,10,+1):
    final = final + bytes([10])
# Create a socket (SOCK_STREAM means a TCP socket)
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    # Connect to server and send data
    data = "dfqweqwe"
    sock.connect((HOST, PORT))
    #sock.sendall(bytes(final + "\n", "utf-8"))
    #sock.sendall(final)
    sock.sendall(final)

    # Receive data from the server and shut down
    received = str(sock.recv(1024), "utf-8")

print("Sent:     {}".format(final))
print("Received: {}".format(received))
