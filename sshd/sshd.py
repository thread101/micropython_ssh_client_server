from unix import shell
import socket
import json

class sshD(shell):
    def __init__(self, port: int=22):
        super().__init__()
        assert self.env.INTERFACE.isconnected(), "No interface connected"
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        saddr = socket.getaddrinfo("0.0.0.0", port)[0][-1]
        s.bind(saddr)
        s.listen(1)
        self.sock = s
        self.client = None
        self.port = port

    def stdin(self, *args, **kwargs):
        output = " ".join(args)
        if self.client is None: return "exit"
        try:
            self.client.send(output.encode())
            inp = self.client.recv(1024).decode()
            if len(inp) == 0: return "exit"
            return inp
        except Exception as e:
            print(f"error (stdin) {e}")
            return "exit"

    def stdout(self, *args, **kwargs):
        output = " ".join(args)
        output += kwargs['end'] if "end" in kwargs else "\n"
        try:
            self.client.send(output.encode())
        except Exception as e:
            print(f"error (stdout) {e}")
            self.client = None
            self.logout()
            
    def stderr(self, error: str):
        self.env.update_error(error)
        self.stdout(f"\033[31;1m[Error]: \033[0m{error}")
        
    def run(self):
        ip = self.env.INTERFACE.ifconfig()[0]
        print(f"sshd running on {ip}:{self.port}")
        running = True
        while running:
            try:
                client, addr = self.sock.accept()
                print(f"connection from {addr[0]}:{addr[1]}")
                user = client.recv(1024).decode('utf-8').strip()
                if len(user) == 0: continue
                print(f"ssh login for {user}")
                self.client = client
                super().run(user)
            except Exception as e:
                print(f"Exception {e}")
            except KeyboardInterrupt:
                print("Exiting sshd ... ")
                running = False
            finally:
                print("client disconnected")
                try: self.client.close()
                except Exception: pass
                self.client = None 

        print("Ending sshd session")
        self.sock.close()


if __name__ == "__main__":
    sshD(port=22).run()
