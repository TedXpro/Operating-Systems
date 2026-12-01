import socket
from threading import Thread, Semaphore
import signal
import time
import sys


class Server:
    BYTE = 1024
    PORT = 5432
    ADDRESS = ''
    MAX_CONNECTIONS = 4
    ENCODING = 'utf-8'
    BACKUP_INTERVAL = 30
    BACKUP_FILE = 'chat_history.txt'

    def __init__(self):
        self.s_sock = None
        self.clients = {}
        self.clients_sem = Semaphore(1)
        self.history = []
        self.history_sem = Semaphore(1)
        self.print_sem = Semaphore(1)
        self.shutting_down = False

    def safe_print(self, text):
        with self.print_sem:
            print(text, flush=True)

    def handler_print(self, text):
        """Print safely from a signal handler without risking a deadlock."""
        acquired = self.print_sem.acquire(timeout=1)
        print(text, flush=True)
        if acquired:
            self.print_sem.release()

    def add_to_history(self, line):
        chat = f"{time.strftime('%H:%M:%S')} {line}"
        with self.history_sem:
            self.history.append(chat)

    def send_to_all(self, message, exclude=None):
        """Must be called while holding self.clients_sem."""
        encoded_message = message.encode(self.ENCODING)
        for user, sock in self.clients.items():
            if user == exclude:
                continue
            try:
                sock.sendall(encoded_message)
            except OSError:
                pass

    def flush_history(self, announce_empty=False):
        if not self.history_sem.acquire(timeout=1):
            return
        try:
            curr_copy = list(self.history)
            self.history.clear()
        finally:
            self.history_sem.release()

        if curr_copy:
            try:
                with open(self.BACKUP_FILE, 'a', encoding=self.ENCODING) as f:
                    for line in curr_copy:
                        f.write(line + '\n')
                self.handler_print(f"[backup] Saved {len(curr_copy)} line(s) to {self.BACKUP_FILE}")
            except OSError as exc:
                self.handler_print(f"[backup] Could not write to {self.BACKUP_FILE}: {exc}")
        elif announce_empty:
            self.handler_print("[backup] No new messages to back up.")

    def alarm_handler(self, signum, frame):
        self.flush_history(announce_empty=True)
        signal.alarm(self.BACKUP_INTERVAL)

    def interrupt_handler(self, signum, frame):
        self.shutting_down = True
        signal.alarm(0)
        self.handler_print("Shutting down the server...")

        acquired = self.clients_sem.acquire(timeout=1)
        sockets = list(self.clients.values())
        self.clients.clear()
        if acquired:
            self.clients_sem.release()

        for sock in sockets:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                sock.close()
            except OSError:
                pass

        if self.s_sock is not None:
            try:
                self.s_sock.close()
            except OSError:
                pass

        self.flush_history()
        self.handler_print(f"Closed {len(sockets)} client connection(s) and the server socket. Goodbye!")
        sys.exit(0)

    def run_server(self):
        signal.signal(signal.SIGALRM, self.alarm_handler)
        signal.signal(signal.SIGINT, self.interrupt_handler)
        signal.signal(signal.SIGTERM, self.interrupt_handler)

        self.s_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.s_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            self.s_sock.bind((self.ADDRESS, self.PORT))
            self.s_sock.listen(self.MAX_CONNECTIONS)
        except OSError as exc:
            print(f"Could not start the server on port {self.PORT}: {exc.strerror}. Is another server already running?")
            self.s_sock.close()
            sys.exit(1)

        signal.alarm(self.BACKUP_INTERVAL)
        self.safe_print(f"Started server on {socket.gethostname()} and port {self.PORT}")

        while True:
            c_socket, address = self.s_sock.accept()
            thread = ClientThread(c_socket, address, self)
            thread.start()


class ClientThread(Thread):
    def __init__(self, c_sock, address, server: Server):
        super().__init__(daemon=True)
        self.c_sock = c_sock
        self.address = address
        self.server = server

    def run(self):
        # --- Phase 1: Handshake (receive username) ---
        try:
            raw = self.c_sock.recv(self.server.BYTE)
            if not raw:
                self.c_sock.close()
                return
            name = raw.decode(self.server.ENCODING, errors='replace').strip()
            if not name:
                self.c_sock.close()
                return
        except OSError:
            self.c_sock.close()
            return

        self.name = name

        # --- Phase 2: Join the room (one critical region) ---
        with self.server.clients_sem:
            if name in self.server.clients:
                try:
                    self.c_sock.sendall(f"Name '{name}' is already taken.\n".encode(self.server.ENCODING))
                except OSError:
                    pass
                self.c_sock.close()
                return

            if not self.server.clients:
                welcome = f'You joined the chat as "{name}". You are the first to join.\n'
            else:
                welcome = f'You joined the chat as "{name}". People in the chat room: {", ".join(self.server.clients.keys())}.\n'

            try:
                self.c_sock.sendall(welcome.encode(self.server.ENCODING))
            except OSError:
                self.c_sock.close()
                return

            self.server.send_to_all(f"{name} joined the chat!\n")
            self.server.clients[name] = self.c_sock

        self.server.safe_print(f'Client "{name}" with address {self.address} connected.')
        self.server.add_to_history(f"{name} joined the chat!")

        # --- Phase 3 & 4: Broadcast loop + guaranteed cleanup ---
        try:
            while True:
                raw = self.c_sock.recv(self.server.BYTE)
                if not raw:
                    break
                text = raw.decode(self.server.ENCODING, errors='replace').strip()
                if not text:
                    continue

                message = f"{name}: {text}"
                self.server.safe_print(message)
                self.server.add_to_history(message)
                with self.server.clients_sem:
                    self.server.send_to_all(f"{message}\n", exclude=name)
        except OSError:
            pass
        finally:
            if not self.server.shutting_down:
                self.server.safe_print(f'Client "{name}" with address {self.address} disconnected.')
                self.server.add_to_history(f"{name} left the chat!")
                with self.server.clients_sem:
                    self.server.clients.pop(name, None)
                    self.server.send_to_all(f"{name} left the chat!\n")
            self.c_sock.close()


if __name__ == '__main__':
    server = Server()
    server.run_server()
    