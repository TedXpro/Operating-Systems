import os
import socket
import sys
import signal
from threading import Thread, Semaphore

class Client:
    PORT = 5432
    ADDRESS = '127.0.0.1'
    ENCODING = 'utf-8'
    BYTE = 1024
    def __init__(self, name):
        self.name = name
        self.c_sock = None
        self.print_sem = Semaphore(1)
        self.leaving = False

    def leave_handler(self, signum, frame, exit_code=0):
        self.leaving = True

        acquired = self.print_sem.acquire(timeout=1)
        print("Disconnected from server.", flush=True)
        if acquired:
            self.print_sem.release()

        if self.c_sock is not None:
            try:
                self.c_sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

            try:
                self.c_sock.close()
            except OSError:
                pass
        sys.exit(exit_code)

    def connect(self):
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            client_socket.connect((self.ADDRESS, self.PORT))
            return client_socket
        except ConnectionRefusedError:
            print(f"Could not connect to the server at {self.ADDRESS}:{self.PORT}. Is it running?")
            client_socket.close()
            sys.exit(1)
        except OSError as exc:
            print(f"Connection error: {exc}")
            client_socket.close()
            sys.exit(1)

    def run(self):
        signal.signal(signal.SIGINT, self.leave_handler)
        signal.signal(signal.SIGTERM, self.leave_handler)

        self.c_sock = self.connect()
        print(f"Connected to server {self.ADDRESS} on port {self.PORT}", flush=True)

        try:
            self.c_sock.sendall(self.name.encode(self.ENCODING))
            reply = self.c_sock.recv(self.BYTE)
            if not reply:
                print("Server closed the connection.")
                self.c_sock.close()
                sys.exit(1)
            print(reply.decode(self.ENCODING, errors='replace'), end='', flush=True)
        except OSError as exc:
            print(f"Connection error: {exc}")
            self.c_sock.close()
            sys.exit(1)

        Receiver(self).start()

        send_error = False
        while True:
            try:
                text = input()
            except EOFError:
                break

            if not text.strip():
                continue

            try:
                self.c_sock.sendall(text.encode(self.ENCODING))
            except OSError:
                with self.print_sem:
                    print("Lost connection to the server while sending. Shutting down.", flush=True)
                send_error = True
                break

        self.leave_handler(None, None, exit_code=1 if send_error else 0)


class Receiver(Thread):
    def __init__(self, client: Client):
        super().__init__(daemon=True)
        self.client = client

    def run(self):
        while True:
            try:
                raw = self.client.c_sock.recv(self.client.BYTE)
            except OSError:
                raw = b''
            if not raw:
                if self.client.leaving:
                    return
                with self.client.print_sem:
                    print("Server closed the connection.", flush=True)
                os.kill(os.getpid(), signal.SIGINT)
                break

            with self.client.print_sem:
                print(raw.decode(self.client.ENCODING, errors='replace'), end='', flush=True)

if __name__ == '__main__':
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        sys.exit('You must pass the client name as a command line argument.')
    Client(sys.argv[1].strip()).run()