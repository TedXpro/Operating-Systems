"""
Lab 2 practice: sockets, threads and signals for the chat room.

Every exercise below is a "Write Code" prompt followed by an empty function (or two:
a server and a client). Replace each `raise NotImplementedError(...)` with your code.
The concept guide is in LAB_2/README.md, section 4 (section 3 maps the slides and class code).

How to run (inside Docker, see LAB_2/README.md section 7; one terminal per process):

    python -u lab2_practice.py <exercise> [role] [arguments...]

    python -u lab2_practice.py 1                      # exercise without roles
    python -u lab2_practice.py 2 server               # terminal 1
    python -u lab2_practice.py 2 client "hi there"    # terminal 2
    python -u lab2_practice.py 7 client Alice

Exercise -> rubric criterion it trains
    1  bytes <-> str ...................... all
    2  echo server & client ............... 4  client connects
    3  detecting a disconnect ............. 5  client disconnects
    4  server down / port busy ............ 1  error handling
    5  socket breaks while sending ........ 1  error handling
    6  one thread per client .............. 4  client connects
    7  joins & leaves (shared registry) ... 4, 5, 7
    8  broadcast with sender's name ....... 6  message broadcast
    9  typing while receiving ............. 8, 9
    10 the chat client .................... 7, 8, 9, 1
    11 backup every N seconds ............. 2  data back-up
    12 CTRL+C closes everything ........... 3  connection closing
    13 (bonus) message framing ............ robustness
"""

import os
import signal
import socket
import sys
import time

from threading import Thread, Semaphore, active_count

PORT = 5555                  # practice port (the lab uses 5432, so both can run at once)
SERVER_ADDRESS = ''          # '' = listen on every interface
CLIENT_ADDRESS = '127.0.0.1'
ENCODING = 'utf-8'


# ======================================================================================
# PART A - SOCKET BASICS
# ======================================================================================

"""Write Code - Exercise 1: Bytes <-> strings (warm-up, no sockets).
Sockets only carry bytes. Write ex1() that:
  1. encodes the string 'Hello, José!' with utf-8 and prints the bytes, how many bytes
     there are and how many characters the string has (they differ - why?);
  2. decodes the bytes back and prints 'Round trip OK: ...' if you got the same string;
  3. tries to encode the same string with 'ascii' inside try/except UnicodeEncodeError and
     prints the error instead of crashing;
  4. prints whether empty bytes b'' is falsy (this is how you'll detect a closed connection).

Expected output:
    b'Hello, Jos\\xc3\\xa9!' 13 bytes (12 characters)
    Round trip OK: Hello, José!
    ascii can't encode it: 'ascii' codec can't encode character '\\xe9' in position 10: ordinal not in range(128)
    Empty bytes means the connection closed: True
"""

def ex1():
    data_to_send = "Hello, José!"
    encoded_data = data_to_send.encode(ENCODING)
    print(encoded_data)

    decoded_data = encoded_data.decode(ENCODING)
    if decoded_data == data_to_send:
        print("Round trip OK!...")
        print(decoded_data)

    try:
        ascii_encode = data_to_send.encode('ascii')
        print(ascii_encode)
        ascii_decode = ascii_encode.decode('ascii')
        print(ascii_decode)
    except UnicodeEncodeError as exc:
        print("Cant encode unique characters")
        print("Error: ", exc)

    data = b''
    if not data:
        print('Connection is closed!')

"""Write Code - Exercise 2: Echo server and client (one client at a time).
Helper: write make_server_socket() that creates an AF_INET / SOCK_STREAM socket, sets
SO_REUSEADDR (before bind!), binds to (SERVER_ADDRESS, PORT), calls listen(4) and returns
it. You will reuse it in almost every server below.

Server, ex2_server():
  - print 'Server listening on port 5555'
  - forever: accept() a client, print 'Connected: <address>', recv() ONE message, print
    'Received: <text>', send it back in UPPER CASE with sendall(), close the client socket.
Client, ex2_client(text='hello'):
  - connect to (CLIENT_ADDRESS, PORT), send `text`, recv() the reply, print
    'Server replied: <reply>', close.

Expected:
    terminal 1 (server)                       terminal 2 (client: 2 client "hello there")
    Server listening on port 5555             Server replied: HELLO THERE
    Connected: ('127.0.0.1', 45376)
    Received: hello there

Test: run the client a few times. Stop the server with CTRL+C (a KeyboardInterrupt
traceback is fine for now, exercise 12 fixes it) and restart it straight away.
Think: comment out the SO_REUSEADDR line, connect a client, stop and restart the server.
What error do you get and why? (README 4.2)
"""

def make_server_socket():
    sev_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sev_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sev_socket.bind((SERVER_ADDRESS, PORT))
    sev_socket.listen(4)

    return sev_socket


def ex2_server():
    ser_socket = make_server_socket()
    print(f'Server listening on port: {PORT}')
    while True:
        c_sock, address = ser_socket.accept()
        print(f'Connected: {address}')

        mess = c_sock.recv(1024).decode(ENCODING)
        print(f"Received: {mess}")

        mess = mess.upper().encode(ENCODING)
        c_sock.sendall(mess)
        c_sock.close()
        


def ex2_client(text='hello'):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((CLIENT_ADDRESS, PORT))

    client.sendall(text.encode(ENCODING))
    reply = client.recv(1024).decode(ENCODING)
    print(f"Server replied: {reply}")
    client.close()



"""Write Code - Exercise 3: Detecting a disconnect (recv returns b'').
Server, ex3_server(): accept one client at a time, then keep receiving from it in a loop
and print '<address> says: <text>' for every chunk. When recv() returns b'' print
'<address> disconnected', close the socket and go back to accept() for the next client.
Client, ex3_client(delay='1'): connect, send 'message 1', 'message 2', 'message 3' with
float(delay) seconds between them, close, print 'Client done'.

Expected server output with `3 client 1`:
    Connected: ('127.0.0.1', 45408)
    ('127.0.0.1', 45408) says: message 1
    ('127.0.0.1', 45408) says: message 2
    ('127.0.0.1', 45408) says: message 3
    ('127.0.0.1', 45408) disconnected

Think: now run `3 client 0` (no pause). You will probably see
    ('127.0.0.1', 44822) says: message 1message 2message 3
Why? (README 4.4: TCP is a stream, not a list of messages.)
Think: start two clients at the same time. What happens to the second one, and why?
"""

def ex3_server():
    server = make_server_socket()
    print(f"Server started on: {PORT}")
    while True:
        c_sock, address = server.accept()
        print(f'Connected: {address}')

        while True:
            raw = c_sock.recv(1024)
            if not raw:
                print(f"{address} disconnected")
                break

            data = raw.decode(ENCODING)
            print(f"{address} says: {data}")
        c_sock.close()


def ex3_client(delay='1'):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((CLIENT_ADDRESS, PORT))

    delay = float(delay)
    client.sendall("message 1".encode(ENCODING))
    time.sleep(delay)
    client.sendall("message 2".encode(ENCODING))
    time.sleep(delay)
    client.sendall("message 3".encode(ENCODING))
    client.close()
    print("Client done")

# ======================================================================================
# PART B - ERROR HANDLING                                       (rubric: error handling)
# ======================================================================================

"""Write Code - Exercise 4: The server is not running / the port is busy.
Helper: write connect_or_exit() that creates a socket, connects to (CLIENT_ADDRESS, PORT)
and returns it. If connect() raises ConnectionRefusedError print
    Could not connect to the server at 127.0.0.1:5555. Is it running?
and sys.exit(1). Catch any other OSError too and print a message that includes the error.
Reuse connect_or_exit() in every client from now on.

Client, ex4_client(): connect_or_exit(), print 'Connected!', close.
Server, ex4_server(): like make_server_socket(), but if bind() raises OSError print
    Could not start the server on port 5555: Address already in use. Is another server already running?
(use the exception's .strerror) and sys.exit(1). If bind works, print 'Listening on port 5555'
and accept-and-close clients forever.

Test:
  1. No server running -> `4 client` prints the message above, `echo $?` shows 1.
  2. Start `3 server` in terminal 1 -> `4 client` prints 'Connected!'.
  3. With `3 server` still running -> `4 server` prints the "Address already in use" message.
"""

def connect_or_exit():
    con_o_exit = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        con_o_exit.connect((CLIENT_ADDRESS, PORT))
        return con_o_exit
    except ConnectionRefusedError as exc:
        print(f"Could not connect to the server at {CLIENT_ADDRESS}:{PORT}. Is it running?")
        con_o_exit.close()
        sys.exit(1)
    except OSError as exc:
        print(f"Connection error: {exc}")
        con_o_exit.close()
        sys.exit(1)


def ex4_client():
    client = connect_or_exit()
    print("Connected!")
    client.close()

def ex4_server():
    try:
        server = make_server_socket()
    except OSError as exc:
        print(f"Could not start the server on port {PORT}: {exc.strerror}. Is another server already running?")
        sys.exit(1)

    print(f"Listening on port {PORT}")
    while True:
        c_sock, address = server.accept()
        c_sock.close()


"""Write Code - Exercise 5: The socket breaks while sending.
Server, ex5_server(): same as exercise 3, but treat a ConnectionResetError from recv()
exactly like b'' (the client vanished).
Client, ex5_client(): connect_or_exit(), then loop forever: sendall(f'tick {i}'), print
'sent tick i', sleep 1 s. If sending raises BrokenPipeError or ConnectionResetError, do NOT
crash with a traceback: print
    Lost connection to the server while sending (BrokenPipeError). Shutting down.
(use type(e).__name__), close the socket and sys.exit(1).

Test: start the server, start the client, wait 3 ticks, then CTRL+C the server.
Expected client output:
    sent tick 1
    sent tick 2
    sent tick 3
    sent tick 4          <- printed AFTER the server died!
    Lost connection to the server while sending (BrokenPipeError). Shutting down.
Think: why did one more send "succeed" after the server was gone? What does that mean
for where your chat client should detect a dead server? (README 4.12)
"""

def ex5_server():
    server = make_server_socket()
    print(f"Server started on: {PORT}")
    while True:
        c_sock, address = server.accept()
        print(f'Connected: {address}')

        while True:
            try:
                raw = c_sock.recv(1024)
            except ConnectionResetError:
                raw = b''
            if not raw:
                print(f"{address} disconnected")
                break

            data = raw.decode(ENCODING)
            print(f"{address} says: {data}")
        c_sock.close()

def ex5_client():
    client = connect_or_exit()
    i = 1
    while True:
        try:
            client.sendall(f"tick {i}".encode(ENCODING))
        except (BrokenPipeError, ConnectionResetError) as e:
            print(f"Lost connection to the server while sending ({type(e).__name__}). Shutting down.")
            client.close()
            sys.exit(1)
        print(f"Sent tick {i}")
        i += 1
        time.sleep(1)


# ======================================================================================
# PART C - THE SERVER                         (rubric: connects, disconnects, broadcast)
# ======================================================================================
# Lab 1 habit to keep: from exercise 6 on, wrap every print() a thread does in a
# print_sem = Semaphore(1), as in Lab 1's ticket_store.py. Inside signal handlers
# (exercises 11 and 12) use print_sem.acquire(timeout=1) instead: a plain acquire()
# can freeze the program (LAB_2/README.md section 6.3).

"""Write Code - Exercise 6: One thread per client.
Server, ex6_server(): the main thread only loops accept() and starts an EchoThread for
each client. Write class EchoThread(Thread):
  - __init__(self, c_socket, address) must call super().__init__(daemon=True)
  - run(): print '<address> connected (clients now: N)' where N = active_count() - 1
    (all threads minus the main one), then loop: recv(), send back b'echo: ' + data; when
    the client disconnects (b'' or OSError) close the socket and print '<address> disconnected'.
Client, ex6_client(): connect_or_exit(), then loop: text = input('> '), stop on 'quit' or
EOFError (CTRL+D), sendall(text), recv() the reply, print it. Close at the end.

Test: start the server and THREE clients in three terminals and type in all of them.
Expected server output:
    ('127.0.0.1', 44888) connected (clients now: 1)
    ('127.0.0.1', 44900) connected (clients now: 2)
    ('127.0.0.1', 44908) connected (clients now: 3)
Think: run the same three clients against `3 server`. Why does only one get answers?
Think: remove super().__init__(...). What error do you get?
"""
class EchoThread(Thread):
    def __init__(self, c_sock, address):
        super().__init__(daemon=True)
        self.c_sock = c_sock
        self.address = address

    def run(self):
        print(f"{self.address} connected (clients now: {active_count() - 1})")
        while True:
            try:
                raw = self.c_sock.recv(1024)
                if not raw:
                    break
                self.c_sock.sendall(b'echo: ' + raw)
            except OSError:
                break

        self.c_sock.close()
        print(f"{self.address} disconnected")

def ex6_server():
    server = make_server_socket()
    print(f"Server started on: {PORT}")
    while True:
        c_sock, address = server.accept()
        thread = EchoThread(c_sock, address)
        thread.start()


def ex6_client():
    client = connect_or_exit()
    while True:
        try:
            text = input('> ')
        except EOFError:
            break

        if text == 'quit':
            break
        if not text:
            continue
        client.sendall(text.encode(ENCODING))

        reply = client.recv(1024).decode(ENCODING)
        if not reply:
            print("Server closed the connection")
            break
        print(f"Reply {reply}")

    client.close()


"""Write Code - Exercise 7: Joins and leaves with a shared registry (sections 5 and 6).
Shared state at module level: clients = {} (name -> socket) and clients_sem = Semaphore(1).
Protocol: the FIRST thing a client sends is its name.

Server, ex7_server(): thread per client (copy exercise 6). In the client thread:
  On connect:
    1. name = first recv(); print 'Client at <address> joined as <name>'          (handout 5.1)
    2. send the newcomer the list of the OTHER users, ending in '\\n':
       'Connected users: Alice, Bob' or 'You are the first one in the room'      (handout 5.2)
    3. send every other user '<name> joined the chat\\n'                          (handout 5.3)
    4. add the newcomer to `clients`
    Do 2-4 while holding clients_sem (why must it be one critical region?).
  Then loop recv() until the client leaves (b'' or OSError). Just print its messages.
  On disconnect (use try/finally so it always runs):
    1. print '<name> left'                                                       (handout 6.1)
    2. remove it from `clients` and close its socket                             (handout 6.2)
    3. send the remaining users '<name> left the chat\\n'                         (handout 6.3)
  Tip: write send_to_all(message, exclude=None), called while holding clients_sem, that
  sendall()s to every client except `exclude` and ignores OSError for dead sockets.
Client, ex7_client(name): connect_or_exit(), send the name, then loop: recv(), print
the text with end='' and flush=True; on b'' print 'Server closed the connection.' and stop.

Test: server, then Alice, Bob, Carol (in that order), then CTRL+C Bob's client.
Expected:
    server                                   Alice                         Carol
    Client at (...) joined as Alice          You are the first one ...     Connected users: Alice, Bob
    Client at (...) joined as Bob            Bob joined the chat           Bob left the chat
    Client at (...) joined as Carol          Carol joined the chat
    Bob left                                 Bob left the chat
Bonus: refuse a name that is already taken ('Name taken', then close that connection).
"""

class ClientThread(Thread):
    def __init__(self, c_sock, address, clients, clients_sem, print_sem):
        super().__init__(daemon=True)
        self.c_sock = c_sock
        self.address = address
        self.clients = clients
        self.clients_sem = clients_sem
        self.print_sem = print_sem

    def safe_print(self, text):
        with self.print_sem:
            print(text)

    def send_to_all(self, message, exclude=None):
        """Must be called while holding self.clients_sem."""
        encoded_message = message.encode(ENCODING)
        for user, sock in self.clients.items():
            if user == exclude:
                continue
            try:
                sock.sendall(encoded_message)
            except OSError:
                pass  # that client's own thread will clean it up

    def run(self):
        # --- PHASE 1: Handshake (receive the client's name) ---
        try:
            raw = self.c_sock.recv(1024)
            if not raw:
                self.c_sock.close()
                return
            name = raw.decode(ENCODING).strip()
        except OSError:
            self.c_sock.close()
            return

        self.safe_print(f"Client at {self.address} joined as {name}")

        # --- PHASE 2: Join the room (one critical region) ---
        with self.clients_sem:
            if not self.clients:
                welcome = "You are the first one in the room\n"
            else:
                welcome = f"Connected users: {', '.join(self.clients.keys())}\n"

            try:
                self.c_sock.sendall(welcome.encode(ENCODING))
            except OSError:
                self.c_sock.close()
                return

            self.send_to_all(f"{name} joined the chat\n")
            self.clients[name] = self.c_sock

        # --- PHASE 3 & 4: Listen until disconnect, ALWAYS clean up ---
        try:
            while True:
                raw = self.c_sock.recv(1024)
                if not raw:
                    break
                text = raw.decode(ENCODING).strip()
                self.safe_print(f"{name}: {text}")
        except OSError:
            pass
        finally:
            self.safe_print(f"{name} left")
            with self.clients_sem:
                self.clients.pop(name, None)
                self.send_to_all(f"{name} left the chat\n")
            self.c_sock.close()


def ex7_server():
    server = make_server_socket()
    clients = {}
    clients_sem = Semaphore(1)
    print_sem = Semaphore(1)
    print(f"Server started on: {PORT}")
    while True:
        c_sock, address = server.accept()
        thread = ClientThread(c_sock, address, clients, clients_sem, print_sem)
        thread.start()


def ex7_client(name):
    client = connect_or_exit()
    try:
        client.sendall(name.encode(ENCODING))
        while True:
            raw = client.recv(1024)
            if not raw:
                print("Server closed the connection.")
                break
            print(raw.decode(ENCODING), end='', flush=True)
    except OSError as exc:
        print(f"Connection error: {exc}")
    finally:
        client.close()


"""Write Code - Exercise 8: Broadcast with the sender's name.
Server, ex8_server(): copy your exercise 7 server. Every message received from <name> is
stripped and sent to every OTHER connected client as '<name>: <text>\\n' (never back to the
sender). Also print '<name>: <text>' in the server console. Hold clients_sem while
broadcasting, and make sure one broken client socket doesn't stop the broadcast.
Client, ex8_client(name, *messages): connect_or_exit(), send the name, WAIT for the welcome
line (recv() and print it), then send each message 1 s apart (print 'sent: <msg>'), close.
Why wait for the welcome first? Because then the server is guaranteed to receive the name
on its own and not glued to the first message (README 4.4 / 4.7).

Test: server, then `7 client Alice` (listener), then
    python -u lab2_practice.py 8 client Bob "hi all" "how are you?"
Expected in Alice's terminal:
    You are the first one in the room
    Bob joined the chat
    Bob: hi all
    Bob: how are you?
    Bob left the chat
"""

class BroadcastThread(Thread):
    def __init__(self, c_sock, address, clients, clients_sem, print_sem):
        super().__init__(daemon=True)
        self.c_sock = c_sock
        self.address = address
        self.clients = clients
        self.clients_sem = clients_sem
        self.print_sem = print_sem

    def safe_print(self, text):
        with self.print_sem:
            print(text)

    def send_to_all(self, message, exclude=None):
        """Must be called while holding self.clients_sem."""
        encoded_message = message.encode(ENCODING)
        for user, sock in self.clients.items():
            if user == exclude:
                continue
            try:
                sock.sendall(encoded_message)
            except OSError:
                pass  # that client's own thread will clean it up

    def run(self):
        # --- PHASE 1: Handshake (receive the client's name) ---
        try:
            raw = self.c_sock.recv(1024)
            if not raw:
                self.c_sock.close()
                return
            name = raw.decode(ENCODING).strip()
        except OSError:
            self.c_sock.close()
            return

        self.safe_print(f"Client at {self.address} joined as {name}")

        # --- PHASE 2: Join the room (one critical region) ---
        with self.clients_sem:
            if not self.clients:
                welcome = "You are the first one in the room\n"
            else:
                welcome = f"Connected users: {', '.join(self.clients.keys())}\n"

            try:
                self.c_sock.sendall(welcome.encode(ENCODING))
            except OSError:
                self.c_sock.close()
                return

            self.send_to_all(f"{name} joined the chat\n")
            self.clients[name] = self.c_sock

        # --- PHASE 3 & 4: Listen until disconnect, ALWAYS clean up ---
        try:
            while True:
                raw = self.c_sock.recv(1024)
                if not raw:
                    break
                text = raw.decode(ENCODING).strip()
                message = f"{name}: {text}"
                self.safe_print(message)
                with self.clients_sem:
                    self.send_to_all(f"{message}\n", name)
        except OSError:
            pass
        finally:
            self.safe_print(f"{name} left")
            with self.clients_sem:
                self.clients.pop(name, None)
                self.send_to_all(f"{name} left the chat\n")
            self.c_sock.close()

def ex8_server():
    server = make_server_socket()
    clients = {}
    clients_sem = Semaphore(1)
    print_sem = Semaphore(1)
    print(f"Server started on: {PORT}")
    while True:
        c_sock, address = server.accept()
        thread = BroadcastThread(c_sock, address, clients, clients_sem, print_sem)
        thread.start()

def ex8_client(name, *messages):
    client = connect_or_exit()
    try:
        client.sendall(name.encode(ENCODING))
        reply = client.recv(1024)
        print(reply.decode(ENCODING), end='')

        for mess in messages:
            client.sendall(mess.encode(ENCODING))
            print(f"sent: {mess}")
            time.sleep(1)
            
    except OSError as exc:
        print(exc)
    finally:
        client.close()


# ======================================================================================
# PART D - THE CLIENT                      (rubric: room joining, displaying, sending)
# ======================================================================================

"""Write Code - Exercise 9: Typing while receiving (threads + input, no sockets).
Like ClassCodes/printer_thread.py. Write class Notifier(Thread) (daemon) whose run() loops
forever: sleep 3 s, then print '[notification] new message #i' with flush=True.
ex9(): start a Notifier, then loop in the main thread: text = input('> '); stop on 'quit'
or EOFError; otherwise print 'You typed: <text>'. Print 'Bye!' at the end.

Expected (notifications appear while you're typing - that's the point):
    > one
    You typed: one
    > [notification] new message #1
    two
    You typed: two
    > quit
    Bye!
Think: remove daemon=True. What happens after you type quit? Why?
"""

class Notifier(Thread):
    def __init__(self, print_sem):
        super().__init__(daemon=True)
        self.print_sem = print_sem

    def run(self):
        i = 1
        while True:
            time.sleep(3)
            with self.print_sem:
                print(f'[notification] new message #{i}', flush=True)
            i += 1


def ex9():
    print_sem = Semaphore(1)
    Notifier(print_sem).start()

    while True:
        try:
            text = input('> ')
        except EOFError:
            break
        if text == 'quit':
            break
        with print_sem:
            print(f'You typed: {text}')

    with print_sem:
        print('Bye!')


"""Write Code - Exercise 10: The chat client.
ex10_client(name), to be used with your exercise 8 server:
  1. connect_or_exit(), send the name.
  2. recv() the welcome line and print it                             <- room joining (7)
  3. start a daemon Receiver(Thread) that loops recv() and prints every chunk at once
     with end='' and flush=True                                       <- instant display (8)
  4. main thread loops: text = input(); skip empty lines; sendall(text)  <- sending (9)
  5. if sendall() raises OSError: print 'Lost connection to the server while sending.
     Shutting down.' and leave the loop; on EOFError/KeyboardInterrupt leave the loop too.
     After the loop close the socket and print 'Bye!'.
  6. when the Receiver gets b'' (or OSError) the SERVER is gone: print
     'Server closed the connection.' and end the WHOLE program. sys.exit() won't work there
     (it only ends that thread). Use os.kill(os.getpid(), signal.SIGINT): that raises
     KeyboardInterrupt in the main thread, even while it waits in input().

Test: exercise 8 server + `10 client Alice` + `10 client Bob`. Chat, then CTRL+C the server.
Expected in Alice's terminal:
    You are the first one in the room
    Bob joined the chat
    hello bob                      <- what Alice typed
    Bob: hey alice
    Server closed the connection.
    Bye!                           <- Alice's client exits on its own
"""
class Reviever(Thread):
    def __init__(self, c_sock, print_sem):
        super().__init__(daemon=True)
        self.c_sock = c_sock
        self.print_sem = print_sem

    def run(self):
        while True:
            try:
                raw = self.c_sock.recv(1024)
            except OSError:
                raw = b''
            if not raw:
                with self.print_sem:
                    print("Server closed the connection", flush=True)
                os.kill(os.getpid(), signal.SIGINT)
                break
            with self.print_sem:
                print(raw.decode(ENCODING), end='', flush=True)

def ex10_client(name):
    client = connect_or_exit()
    print_sem = Semaphore(1)
    try:
        client.sendall(name.encode(ENCODING))
        reply = client.recv(1024)
        if not reply:
            print("Server closed the connection")
            client.close()
            return
        
        print(reply.decode(ENCODING), end='', flush=True)
        
    except OSError as exc:
        print(f"Connection error: {exc}")
        client.close()
        return
    
    reviever = Reviever(client, print_sem)
    reviever.start()

    while True:
        try:
            text = input()
        except (EOFError, KeyboardInterrupt):
            break
        if not text.strip():
            continue
        try:
            client.sendall(text.encode(ENCODING))
        except OSError:
            with print_sem:
                print("Lost connection to the server while sending. Shutting down.")
            break

    client.close()
    print("Bye")


# ======================================================================================
# PART E - SIGNALS                                 (rubric: data back-up, closing)
# ======================================================================================

"""Write Code - Exercise 11: Back up every N seconds (SIGALRM + Semaphore).
Shared state: pending = [] (messages not yet backed up) and history_sem = Semaphore(1).
Constants: BACKUP_INTERVAL = 5 (30 in the lab) and BACKUP_FILE = 'chat_backup.txt'.
  - class ChatSimulator(Thread) (daemon): forever, every 0.5 s append a line like
    f'{time.strftime("%H:%M:%S")} user{i % 3 + 1}: message {i}' to `pending`, holding
    history_sem.
  - backup_handler(signum, frame): holding history_sem, take every pending line out of the
    list; append them to BACKUP_FILE (mode 'a', one line each); print
    '[backup] saved N messages to chat_backup.txt'; then RE-ARM with
    signal.alarm(BACKUP_INTERVAL).
  - ex11(): register the handler for SIGALRM, signal.alarm(BACKUP_INTERVAL), start the
    simulator, then keep the main thread alive (while True: signal.pause()).

Test: delete chat_backup.txt, run for ~16 s, CTRL+C.
Expected: about one line every 5 s:
    [backup] saved 10 messages to chat_backup.txt
    [backup] saved 11 messages to chat_backup.txt
    [backup] saved 10 messages to chat_backup.txt
and `cat chat_backup.txt` shows message 1, 2, 3 ... in order with no gaps and no duplicates.
Think: what happens to the messages created after the last backup when you press CTRL+C?
How would you avoid losing them in the lab? (README 4.10)
Think: why must the ChatSimulator acquire the same semaphore as the handler?
"""
class ChatSimulator(Thread):
    def __init__(self, pending, history_sem):
        super().__init__(daemon=True)
        self.pending = pending
        self.history_sem = history_sem

    def run(self):
        i = 1
        while True:
            with self.history_sem:
                self.pending.append(f"{time.strftime('%H:%M:%S')} user{i % 3 + 1}: message {i}")
            i += 1
            time.sleep(0.5)

BACKUP_INTERVAL = 5
BACKUP_FILE = 'chat_backup.txt'
pending = []
history_sem = Semaphore(1)

def backup_handler(signum, frame):
    if not history_sem.acquire(timeout=1):
        signal.alarm(BACKUP_INTERVAL)
        return
    try:
        to_save = list(pending)
        pending.clear()
    finally:
        history_sem.release()
    
    with open(BACKUP_FILE, 'a', encoding=ENCODING) as f:
        for line in to_save:
            f.write(line + '\n')

    print(f'[backup] saved {len(to_save)} messages to {BACKUP_FILE}')
    signal.alarm(BACKUP_INTERVAL)

def ex11():
    signal.signal(signal.SIGALRM, backup_handler)
    signal.alarm(BACKUP_INTERVAL)
    chat_simulator = ChatSimulator(pending, history_sem)
    chat_simulator.start()
    while True:
        signal.pause()


"""Write Code - Exercise 12: CTRL+C closes every connection.
Server, ex12_server(): copy your exercise 8 server. Keep the listening socket in a global,
and register a SIGINT handler that:
  1. prints 'Shutting down the server...' (with a print_sem, acquire it with timeout=1)
  2. copies the list of client sockets (holding clients_sem), then for each one calls
     shutdown(socket.SHUT_RDWR) and close(), each inside try/except OSError
  3. closes the listening socket
  4. prints 'Closed N client connection(s) and the server socket. Bye!' and sys.exit(0)
  Why shutdown() before close()? close() alone does NOT wake up a thread blocked in recv()
  on Linux; shutdown() does (recv returns b''). (README 4.11)
  Use a global shutting_down flag so client threads skip the "<name> left the chat"
  notifications while the server is going down.
Client, ex12_client(name): copy exercise 10 and register a SIGINT handler that sets a
global `leaving = True`, prints 'Leaving the chat...', shutdown()s and close()s the socket
and sys.exit(0). The Receiver checks `leaving`: if the client itself is leaving it returns
quietly; otherwise the server left, so it prints 'Server closed the connection.' and does
os.kill(os.getpid(), signal.SIGINT) (same clean-up path).

Test (no tracebacks anywhere!):
  1. Server + Alice + Bob + Carol. CTRL+C Bob -> Bob prints 'Leaving the chat...', the server
     prints 'Bob left', Alice and Carol see 'Bob left the chat'.
  2. CTRL+C the server -> server prints
         Shutting down the server...
         Closed 2 client connection(s) and the server socket. Bye!
     and Alice and Carol both print 'Server closed the connection.' + 'Leaving the chat...'
     and exit by themselves.
  3. Restart the server immediately -> no 'Address already in use'.
"""

class Ex12ClientThread(Thread):
    def __init__(self, c_sock, address, server):
        super().__init__(daemon=True)
        self.c_sock = c_sock
        self.address = address
        self.server = server

    def run(self):
        # --- PHASE 1: Handshake (same as Ex 8) ---
        try:
            raw = self.c_sock.recv(1024)
            if not raw:
                self.c_sock.close()
                return
            name = raw.decode(ENCODING).strip()
        except OSError:
            self.c_sock.close()
            return

        self.server.safe_print(f"Client at {self.address} joined as {name}")

        # --- PHASE 2: Join (same as Ex 8) ---
        with self.server.clients_sem:
            if not self.server.clients:
                welcome = "You are the first one in the room\n"
            else:
                welcome = f"Connected users: {', '.join(self.server.clients.keys())}\n"
            try:
                self.c_sock.sendall(welcome.encode(ENCODING))
            except OSError:
                self.c_sock.close()
                return
            self.server.send_to_all(f"{name} joined the chat\n")
            self.server.clients[name] = self.c_sock

        # --- PHASE 3 & 4: Chat loop + cleanup ---
        try:
            while True:
                raw = self.c_sock.recv(1024)
                if not raw:
                    break
                text = raw.decode(ENCODING).strip()
                if not text:
                    continue
                message = f"{name}: {text}"
                self.server.safe_print(message)
                with self.server.clients_sem:
                    self.server.send_to_all(f"{message}\n", exclude=name)
        except OSError:
            pass
        finally:
            if not self.server.shutting_down:
                self.server.safe_print(f"{name} left")
                with self.server.clients_sem:
                    self.server.clients.pop(name, None)
                    self.server.send_to_all(f"{name} left the chat\n")
            self.c_sock.close()

class Ex12Server:
    def __init__(self):
        self.s_sock = None
        self.clients = {}
        self.clients_sem = Semaphore(1)
        self.print_sem = Semaphore(1)
        self.shutting_down = False

    def safe_print(self, text):
        with self.print_sem:
            print(text)

    def send_to_all(self, message, exclude=None):
        """Must be called while holding self.clients_sem."""
        encoded = message.encode(ENCODING)
        for user, sock in self.clients.items():
            if user == exclude:
                continue
            try:
                sock.sendall(encoded)
            except OSError:
                pass

    def shutdown_handler(self, signum, frame):
        self.shutting_down = True

        acquired = self.print_sem.acquire(timeout=1)
        print("Shutting down the server...")
        if acquired:
            self.print_sem.release()

        acquired = self.clients_sem.acquire(timeout=1)
        copy_clients = list(self.clients.values())
        self.clients.clear()
        if acquired:
            self.clients_sem.release()

        for sock in copy_clients:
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

        acquired = self.print_sem.acquire(timeout=1)
        print(f'Closed {len(copy_clients)} client connection(s) and the server socket. Bye!')
        if acquired:
            self.print_sem.release()

        sys.exit(0)

    def run(self):
        signal.signal(signal.SIGINT, self.shutdown_handler)
        try:
            self.s_sock = make_server_socket()
        except OSError as exc:
            print(f"Could not start the server on port {PORT}: {exc.strerror}. Is another server already running?")
            sys.exit(1)

        self.safe_print(f"Server started on: {PORT}")
        while True:
            c_sock, address = self.s_sock.accept()
            Ex12ClientThread(c_sock, address, self).start()


def ex12_server():
    Ex12Server().run()


class Ex12Receiver(Thread):
    def __init__(self, client):
        super().__init__(daemon=True)
        self.client = client

    def run(self):
        while True:
            try:
                raw = self.client.c_sock.recv(1024)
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
                print(raw.decode(ENCODING), end='', flush=True)


class Ex12Client:
    def __init__(self, name):
        self.name = name
        self.c_sock = None
        self.print_sem = Semaphore(1)
        self.leaving = False

    def leave_handler(self, signum, frame):
        self.leaving = True

        acquired = self.print_sem.acquire(timeout=1)
        print("Leaving the chat...")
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

        sys.exit(0)

    def run(self):
        self.c_sock = connect_or_exit()
        signal.signal(signal.SIGINT, self.leave_handler)

        # --- Handshake (same as Ex 10) ---
        try:
            self.c_sock.sendall(self.name.encode(ENCODING))
            reply = self.c_sock.recv(1024)
            if not reply:
                print("Server closed the connection.")
                self.c_sock.close()
                return
            print(reply.decode(ENCODING), end='', flush=True)
        except OSError as exc:
            print(f"Connection error: {exc}")
            self.c_sock.close()
            return

        Ex12Receiver(self).start()

        # --- Main sending loop (same as Ex 10) ---
        while True:
            try:
                text = input()
            except EOFError:
                break
            if not text.strip():
                continue
            try:
                self.c_sock.sendall(text.encode(ENCODING))
            except OSError:
                with self.print_sem:
                    print("Lost connection to the server while sending. Shutting down.")
                break

        self.leave_handler(None, None)


def ex12_client(name):
    Ex12Client(name).run()


# ======================================================================================
# BONUS
# ======================================================================================

"""Write Code - Exercise 13 (bonus): Message framing.
Server, ex13_server(): for every client it accepts, immediately sendall() three lines,
each ending in '\\n': 'Welcome!', 'Connected users: Bob, Carol', 'Dave joined the chat',
then close it. (Wrap the sends in try/except OSError: a client that already left must not
crash the server.)
Client, ex13_client(mode='naive'): connect_or_exit(), sleep 1 s (so all three lines are
already waiting), then:
  - 'naive': ONE recv(1024) and print("One recv() returned:", repr(data))
  - 'lines': write a generator recv_lines(sock) that keeps a text buffer, adds every
    recv() chunk to it, and yields each complete line (split on '\\n'); stop at b''.
    Print 'message: <line>' for each.

Expected:
    $ ... 13 client naive
    One recv() returned: b'Welcome!\\nConnected users: Bob, Carol\\nDave joined the chat\\n'
    $ ... 13 client lines
    message: Welcome!
    message: Connected users: Bob, Carol
    message: Dave joined the chat
Think: the slides suggest fixed-length messages or sending the length first. How would
recv_lines change if every message started with a 4-digit length instead?
"""

def ex13_server():
    raise NotImplementedError('Exercise 13 (server): write your code here')


def ex13_client(mode='naive'):
    raise NotImplementedError('Exercise 13 (client): write your code here')


# ======================================================================================
# Dispatcher: `python -u lab2_practice.py 7 client Alice` calls ex7_client('Alice')
# ======================================================================================

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)

    func_name = f'ex{sys.argv[1]}' + (f'_{sys.argv[2]}' if len(sys.argv) > 2 else '')
    func = globals().get(func_name)

    if not callable(func):
        sys.exit(f'There is no {func_name}() in this file. Usage: python -u lab2_practice.py <exercise> [role] [args...]')

    try:
        func(*sys.argv[3:])
    except NotImplementedError as todo:
        print(f'TODO -> {todo}')
