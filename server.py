#! /usr/bin/env python3
import socket
import threading
PORT = 5050
#SERVER = '192.168.29.8'
SERVER = socket.gethostbyname(socket.gethostname())
server = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
ADDR = (SERVER,PORT)
server.bind(ADDR)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
HEADER = 64
Disconnect = "exit"

#print(socket.AF_INET)

def manage_client(conn , addr):
    print(f"new connection::{addr} is connected.")
    Connected = True
    while Connected:
        msg_lenght = conn.recv(HEADER).decode("utf-8")
        if not msg_lenght:
            return
        msg_lenght = int(msg_lenght)
        msg = conn.recv(msg_lenght).decode("utf-8")
        msg = conn.recv
        print(f"{addr}:{msg}")
        if msg == Disconnect:
             Connected = False
        


def start():
    server.listen()
    while True:
        conn,addr = server.accept()
        
        thread = threading.Thread(target= manage_client , args = (conn , addr))
        thread.start()
        print(f"[active connection]:{threading.active_count() - 1}")
        
print("server is starting")

start()
