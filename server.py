#! /usr/bin/env python3
import socket
import threading
PORT = 6393
SERVER = socket.gethostbyname(socket.gethostname())
server = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
ADDR = (SERVER,PORT)
server.bind(ADDR)
HEADER = 64
Disconnect = "disconnect"

def manage_client(conn , addr):
    print(f"new connection::{addr} is connected.")
    Connected = True
    while Connected:
        msg_lenght = conn.recv(HEADER).decode("utf-8")
        msg_lenght = int(msg_lenght)
        msg = conn.recv(msg_lenght).decode("utf-8")
        print(f"{addr}:{msg}")
        if msg == "disconnect":
             Connected = False
        


def start():
    server.listen()
    while True:
        conn,addr = server.accept()
        
        thread = threading.Thread(target= manage_client , args = (conn , addr))
        thread.start()
        print(f"[active connection]:{thread.active_count() - 1}")
        
print("server is starting")

start()
