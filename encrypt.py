##### encryption program ####
import socket
PORT = 5050
SERVER = '192.168.29.201'
client = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
ADDR = (SERVER, PORT)
client.connect(ADDR)
EXIT = "exit"

if __name__ == "__main__":
  msg = input("ENTER YOUR MESSAGE:")
  msg_bytes = msg.encode('utf-8')



def Encrypt(msg_bytes):
    encrypt_msg  = []
    for ch in msg_bytes:
        ch += 3
        encrypt_msg.append(ch)

    #print(encrypt_msg)
     
    return bytes(encrypt_msg)

# Encrypt(msg_bytes, encrypt_msg)



def send_msg(encrypt_msg_bytes_var):
    client.send(encrypt_msg_bytes_var)

send_msg(Encrypt(msg_bytes))




if __name__ == "__main__":
    print("Original message:", msg_bytes)
    print(f"Encrypted message:{Encrypt(msg_bytes)}")

send_msg(b'exit')