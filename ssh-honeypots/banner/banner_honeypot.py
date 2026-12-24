import socket
from datetime import datetime


server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 2222))
server.listen()
print("Waiting for connections...")


log_file = "logs.txt"

while True:
    connection, address = server.accept()
    connection.settimeout(5)
    now = datetime.now()
    try:
        connection.sendall(b"SSH-2.0-OpenSSH_9.6\r\n")
        data = connection.recv(1024)
    except (TimeoutError, ConnectionError):
        data = b""
    print("connection from", address[0], "on port", address[1])
    print(data)
    connection.close()
    with open(log_file, "a") as f:
        f.write(f"Time: {now} connection from {address[0]} on port {address[1]} sent : {data}\n")
     
    
    
