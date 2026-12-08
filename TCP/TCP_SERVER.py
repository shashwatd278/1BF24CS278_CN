
import socket

serverName = "127.0.0.1"
serverPort = 12530

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serverSocket.bind((serverName, serverPort))
serverSocket.listen(1)

print("The server is ready to receive")

connectionSocket, addr = serverSocket.accept()
print("Connected to:", addr)

# Receive the file name
fileObject = connectionSocket.makefile("rb")
filename = fileObject.readline().decode().strip()

print("Receiving file:", filename)

# Receive the file contents
filecontents = b""

while True:
    data = fileObject.read(1024)

    if not data:
        break

    filecontents += data

# Save the received file
with open("received.txt", "wb") as file:
    file.write(filecontents)

print("File received successfully")
print("Saved as received.txt")

connectionSocket.close()
serverSocket.close()

print("Server connection closed")

