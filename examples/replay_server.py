import socket, threading
import time
import random
import readadara
import sys

HOST = '127.0.0.1'
PORT = 31428 

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((HOST, PORT))
s.listen(4)

filename = sys.argv[1]

def run_server():
	conn, addr = s.accept()
	print("connected")
	af = readadara.AdaraFileReader(filename)
	i = 0
	for p in af.read_generator():
		conn.sendall(p.get_packet_b())
		print("sent", p, i)
		i += 1
	print("Finished")
	while True:
		time.sleep(.1)
	

run_server()
s.close()
