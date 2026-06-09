# MicroPython SSH/USSH Client-Server for Pico W

This repository provides a lightweight SSH-style client/server setup for MicroPython Pico W.
It includes both TCP and UDP versions:

- `ssh/ssh.py` and `sshd/sshd.py` — TCP client/server
- `ssh/ussh.py` and `sshd/usshd.py` — UDP client/server

The UDP version is generally more efficient on the Pico W because the device closes idle TCP sockets closing the connection prematurely.

## Dependency

This project depends on the `unix` shell module from the `micropython_unix_shell` project:

- https://github.com/thread101/micropython_unix_shell

Copy the `unix` module into the Pico W `/lib` directory so that `sshd.py` and `usshd.py` can import it:

- `/lib/unix/__init__.py`

## Installation

Install by copying the `sshd files into the Pico W filesystem under`/lib`.

Recommended layout:

- `/lib/sshd/sshd.py`
- `/lib/sshd/usshd.py`
- `/lib/sshd/__init__.py` (if using the package import path)
- `/lib/unix/__init__.py` from `micropython_unix_shell`

If you prefer to keep the repository structure, copy the full `sshd/` directories into `/lib` and ensure the `unix` dependency is also installed there.

## What you should have

```text
/lib
├── unix
│   ├── __init__.py
│   ├── cli.py
│   └── commands.json
└── sshd
    ├── sshd.py
    ├── usshd.py
    └── __init__.py
```

## Usage

### UDP (recommended for Pico W)

On the Pico W, run the UDP server:

```python
from sshd import usshD

server = usshD(port=22)
server.run()
```

On the host side, run the UDP client:

```sh
python3 ssh/ussh.py user@192.168.100.10 22
```

The client sends input to the Pico W server and prints shell output from the remote shell.

### TCP

On the Pico W, run the TCP server:

```python
from sshd import sshD

server = sshD(port=22)
server.run()
```

On the host side, run the TCP client:

```sh
python3 ssh/ssh.py user@192.168.100.10 22
```

This client connects to the Pico W TCP server and forwards standard input/output.

## Notes

- `usshd.py` uses UDP and is typically more resilient for Pico W network sessions.
- `ssh`/`sshd` are provided for compatibility with standard TCP-style behavior.
- Make sure the Pico W is connected to a network interface before starting the server.
- The Pico W server prints its current IP address and port when launched.

## Project Structure

- `ssh/ssh.py` — TCP client
- `ssh/ussh.py` — UDP client
- `sshd/sshd.py` — TCP server using `unix.shell`
- `sshd/usshd.py` — UDP server using `unix.shell`

## License

This repository includes the existing project license found in `LICENSE`.
