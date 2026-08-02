##### encryption program ####

msg = "secret"
msg_bytes = msg.encode('utf-8')

encrypt_msg  = []
def Encrypt():

    for ch in msg_bytes:
        ch += 3
        encrypt_msg.append(ch)

    #print(encrypt_msg)
    encrypt_msg_bytes = bytes(encrypt_msg)
    return encrypt_msg_bytes


if __name__ == "__main__":
    print("Original message:", msg_bytes)
    print(f"Encrypted message:{Encrypt()}")