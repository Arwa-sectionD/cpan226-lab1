# Name: Arwa Abdirahman
# Student ID: N01709742
# CPAN-226 Lab 1 – HTTPS Client using sockets

from socket import *
import ssl

server_name = "gaia.cs.umass.edu"
server_port = 443

# 1. Create TCP socket
client_socket = socket(AF_INET, SOCK_STREAM)

# 2. Create SSL context
context = ssl.create_default_context()

# 3. Wrap the socket with SSL
secure_socket = context.wrap_socket(client_socket, server_hostname=server_name)

# 4. Connect to HTTPS server
secure_socket.connect((server_name, server_port))

# 5. HTTP request
request = (
    "GET /kurose_ross/interactive/index.php HTTP/1.1\r\n"
    "Host: gaia.cs.umass.edu\r\n"
    "Connection: close\r\n"
    "\r\n"
)

# 6. Send request
secure_socket.send(request.encode())

# 7. Receive response
response = b""
while True:
    data = secure_socket.recv(4096)
    if not data:
        break
    response += data

# 8. Print response
print(response.decode(errors="ignore"))

# 9. Close connection
secure_socket.close()
