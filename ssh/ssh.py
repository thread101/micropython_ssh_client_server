import socket
import threading
import os
import time

ip = "192.168.100.10"
port = 22

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((ip, port))

running = True

def read_loop():
    global running
    while running:
        try:
            data = s.recv(4096).decode()
            if len(data) == 0: continue
        except Exception as e:
            print(f"\nerror (recv) {e}")
            break
        print(data, flush=True, end="")
    if running:
        print("\nsession ended")
        running = False

os.system("clear")
readt = threading.Thread(target=read_loop)
readt.start()

while running:
    inp = input()
    if len(inp) == 0: continue
    try: s.send(inp.encode())
    except Exception as e:
        print(f"\nerror (send) {e}")
        break
    if inp == "exit": break

if running:
    print("waiting for read thread")
    running = False
readt.join()

    
