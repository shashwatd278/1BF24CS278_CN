
import socket

serverName = "127.0.0.1"
serverPort = 12530

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

filename = input("Enter file name: ")

# Send the file name
clientSocket.send(filename.encode())

# Open and send the file
try:
    with open(filename, "rb") as file:
        filecontents = file.read()

    clientSocket.sendall(filecontents)
    clientSocket.shutdown(socket.SHUT_WR)

    print("File sent successfully")

except FileNotFoundError:
    print("File not found")

clientSocket.close()
