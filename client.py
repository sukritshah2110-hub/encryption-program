#! /usr/bin/env python3

import socket

PORT = 5050
client = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
#SERVER = input("enter server IP address:")
SERVER = '192.168.29.201'
ADDR = (SERVER,PORT)
client.connect(ADDR)
HEADER = 64
FORMAT = 'utf-8'
disconnector = 'disconnect'

def send(msg):
	msgen = msg.encode(FORMAT)
	msgen_lenght = len(msgen)
	send_lenght = str(msgen_lenght).encode(FORMAT)
	send_lenght += b' ' * (HEADER - len(send_lenght))
	client.send(send_lenght)
	client.send(msgen)
	

send("hello wolrd")

send(disconnector)


