from unix import shell
import socket
import json

class usshD(shell):
    def __init__(self, port: int=22, home: str="/"):
        assert type(port) == int and port in range(0, 65535), "Port must be an integer in the range (0:65535)"
        super().__init__(home)
        self.client = None
        self.sock = None 
        self.port = port

    def stdin(self, *args, **kwargs):
        if self.sock is None or self.client is None:
            print(f"error no client")
            return "exit"
        prompt = " ".join(args)
        self.sock.sendto(prompt.encode(), self.client)
        inp, addr = self.sock.recvfrom(1024)
        if addr != self.client: return ""
        return inp.decode()

    def stdout(self, *args, **kwargs):
        if self.sock is None or self.client is None:
            print(f"error no client")
            return
        output = " ".join(args)
        output += kwargs['end'] if "end" in kwargs else "\n"
        self.sock.sendto(output.encode(), self.client)
            
    def stderr(self, error: str):
        self.env.update_error(error)
        self.stdout(f"\033[31;1m[Error]: \033[0m{error}")

    def login(self, *args, **kwargs):
        try: super().login(*args, **kwargs)
        except Exception as e:
            self.sock.sendto(f"\033[31;1m[Error]: {str(e)}\033[0m\n".encode(), self.client)
            self.sock.sendto(b"exit\n", self.client)

    def run(self):
        assert self.env.INTERFACE.isconnected(), "No interface connected"
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock_addr = socket.getaddrinfo("0.0.0.0", 22)[0][-1]
        sock.bind(sock_addr)
        self.sock = sock
        ip = self.env.INTERFACE.ifconfig()[0]
        print(f"sshd running on {ip}:{self.port}")
        running = True
        while running:
            try:
                user, client = sock.recvfrom(1024)
                user = user.decode()
                print(f"user: {user}, address: {client}")
                if len(user.strip()) != 0:
                    self.client = client
                    super().run(user)
            except Exception as e:
                print(f"Exception {e}")
            except KeyboardInterrupt:
                print("Exiting sshd ... ")
                running = False
            finally:
                print("client disconnected")
                self.client = None 

        print("Ending sshd session")
        self.sock.close()


if __name__ == "__main__":
    usshD(home="/var").run()
