###### DECRYPTION PROGRAM ######

import socket
import threading

PORT = 5050
#SERVER = '192.168.29.8'
SERVER = socket.gethostbyname(socket.gethostname())
server = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
ADDR = (SERVER,PORT)
server.bind(ADDR)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)


def decrypt(msg , addr):
    decrypt_int = []
    for ch in msg:
        ch -= 3
        decrypt_int.append(ch)
    decrypt_bytes = bytes(decrypt_int)
    message = decrypt_bytes.decode('utf-8')
    print(f"{addr}:{message}")
    
    

def recv(conn , addr):
    print(f"new connection::{addr} is connected.")
    Connected = True
    while Connected:
        msg = conn.recv(2048)
        if not msg:
                return
        if msg == b'exit':
                 print("EXITED")
                 Connected = False
        decrypt(msg , addr)

        
        
                

def start():
    server.listen()
    while True:
        conn ,addr = server.accept()
        
        thread = threading.Thread(target= recv, args = (conn , addr))
        thread.start()
        print(f"[active connection]:{threading.active_count() - 1}")
        
print("server is starting")

start()


        
