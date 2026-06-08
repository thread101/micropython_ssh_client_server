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

server_addr = (ip, port)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(user.encode(), server_addr)
print("Waiting for server response ...")
running = True

def critical(func):
    global running
    def wrapper_func(*args, **kwargs):
        try: func(*args, **kwargs)
        except KeyboardInterrupt:
            print(f"({func.__name__}) Exiting ...")
            running = False
    return wrapper_func

@critical
def read_loop():
    global running
    print(f"connecting to {user}@{ip}:{port}")
    while running:
        data, addr = sock.recvfrom(4096)
        if len(data) == 0 or addr != server_addr: continue
        data = data.decode()
        print(data, flush=True, end="")
        if data[:min([4, len(data)])] == "exit": break
    if running:
        print("\nsession ended")
        running = False

os.system("clear")
readt = threading.Thread(target=read_loop)
readt.start()

@critical
def main():
    global running
    while running:
        inp = input()
        sock.sendto(inp.encode(), server_addr)

    readt.join()

main()
sock.close()

