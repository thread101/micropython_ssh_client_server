import socket
import threading
import os
import time
import sys

try:
    user, ip = sys.argv[1].split("@")
    try: port = int(sys.argv[2])
    except: port = 22
except Exception:
    print(f"\x1b[31;1m\aUsage: {sys.argv[0]} [user]@[ip] [ |port]\x1b[0m")
    exit(1)


s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((ip, port))
s.send(user.encode('utf-8'))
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
        if data.strip() == 'exit': break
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

if running:
    print("waiting for read thread")
    running = False
readt.join()

    
