import paramiko
import socket
from datetime import datetime
import make_key

class Fakeserver(paramiko.ServerInterface):
    def __init__(self,ip):
        self.ip = ip 
        
    def check_auth_password(self, username, password):
        now = datetime.now()
        print(f"Time {now} : {self.ip}, {username}, {password}")
        with open(log_file, "a") as f:
            f.write(f"Time {now} : {self.ip}, {repr(username)}, {repr(password)}\n")
        return paramiko.AUTH_FAILED
    
    
server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 2222))
server.listen()
print("Waiting for connections...")


log_file = "logs.txt"
key = make_key.make_key()
while True:
    connection, address = server.accept()
    connection.settimeout(5)
    
    now = datetime.now()
    ip = address[0]
    print("connection from", address[0], "on port", address[1])
    
    transport = paramiko.Transport(connection)
    
    
    try:
        transport.add_server_key(key)
        
        transport.start_server(
            server=Fakeserver(ip)
        )
        transport.join(30)
        
    except Exception as e:
        print("SSH error:", e)

    finally:
        transport.close()
    
    with open(log_file, "a") as f:
        f.write(f"Time: {now} connection from {address[0]} on port {address[1]}\n")
  
     
    
    