
import socket

serverName = "127.0.0.1"
serverPort = 12000

clientSocket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

filename = input("Enter file name: ")

clientSocket.sendto(
    filename.encode(),
    (serverName, serverPort)
)

filecontents, serverAddress = clientSocket.recvfrom(2048)

content = filecontents.decode()

if content == "File not found":
    print("File not found on server")
else:
    with open("received.txt", "w") as file:
        file.write(content)

    print("File received successfully")
    print("Saved as received.txt")

clientSocket.close()
