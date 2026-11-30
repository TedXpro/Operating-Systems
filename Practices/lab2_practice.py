"""
Lab 2 practice: sockets, threads and signals for the chat room.

Every exercise below is a "Write Code" prompt followed by an empty function (or two:
a server and a client). Replace each `raise NotImplementedError(...)` with your code.
The concept guide is in LAB_2/README.md, section 3.

How to run (inside Docker, see LAB_2/README.md section 5; one terminal per process):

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
    raise NotImplementedError('Exercise 1: write your code here')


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
What error do you get and why? (README 3.2)
"""

def make_server_socket():
    raise NotImplementedError('Exercise 2: write make_server_socket()')


def ex2_server():
    raise NotImplementedError('Exercise 2 (server): write your code here')


def ex2_client(text='hello'):
    raise NotImplementedError('Exercise 2 (client): write your code here')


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
Why? (README 3.4: TCP is a stream, not a list of messages.)
Think: start two clients at the same time. What happens to the second one, and why?
"""

def ex3_server():
    raise NotImplementedError('Exercise 3 (server): write your code here')


def ex3_client(delay='1'):
    raise NotImplementedError('Exercise 3 (client): write your code here')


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
    raise NotImplementedError('Exercise 4: write connect_or_exit()')


def ex4_client():
    raise NotImplementedError('Exercise 4 (client): write your code here')


def ex4_server():
    raise NotImplementedError('Exercise 4 (server): write your code here')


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
for where your chat client should detect a dead server? (README 3.12)
"""

def ex5_server():
    raise NotImplementedError('Exercise 5 (server): write your code here')


def ex5_client():
    raise NotImplementedError('Exercise 5 (client): write your code here')


# ======================================================================================
# PART C - THE SERVER                         (rubric: connects, disconnects, broadcast)
# ======================================================================================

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

def ex6_server():
    raise NotImplementedError('Exercise 6 (server): write your code here')


def ex6_client():
    raise NotImplementedError('Exercise 6 (client): write your code here')


"""Write Code - Exercise 7: Joins and leaves with a shared registry (sections 5 and 6).
Shared state at module level: clients = {} (name -> socket) and clients_sem = Semaphore(1).
Protocol: the FIRST thing a client sends is its name.

Server, ex7_server(): thread per client (copy exercise 6). In the client thread:
  On connect:
    1. name = first recv(); print 'Client at <address> joined as <name>'          (section 5.1)
    2. send the newcomer the list of the OTHER users, ending in '\\n':
       'Connected users: Alice, Bob' or 'You are the first one in the room'      (section 5.2)
    3. send every other user '<name> joined the chat\\n'                          (section 5.3)
    4. add the newcomer to `clients`
    Do 2-4 while holding clients_sem (why must it be one critical region?).
  Then loop recv() until the client leaves (b'' or OSError). Just print its messages.
  On disconnect (use try/finally so it always runs):
    1. print '<name> left'                                                       (section 6.1)
    2. remove it from `clients` and close its socket                             (section 6.2)
    3. send the remaining users '<name> left the chat\\n'                         (section 6.3)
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

def ex7_server():
    raise NotImplementedError('Exercise 7 (server): write your code here')


def ex7_client(name):
    raise NotImplementedError('Exercise 7 (client): write your code here')


"""Write Code - Exercise 8: Broadcast with the sender's name.
Server, ex8_server(): copy your exercise 7 server. Every message received from <name> is
stripped and sent to every OTHER connected client as '<name>: <text>\\n' (never back to the
sender). Also print '<name>: <text>' in the server console. Hold clients_sem while
broadcasting, and make sure one broken client socket doesn't stop the broadcast.
Client, ex8_client(name, *messages): connect_or_exit(), send the name, WAIT for the welcome
line (recv() and print it), then send each message 1 s apart (print 'sent: <msg>'), close.
Why wait for the welcome first? Because then the server is guaranteed to receive the name
on its own and not glued to the first message (README 3.4 / 3.7).

Test: server, then `7 client Alice` (listener), then
    python -u lab2_practice.py 8 client Bob "hi all" "how are you?"
Expected in Alice's terminal:
    You are the first one in the room
    Bob joined the chat
    Bob: hi all
    Bob: how are you?
    Bob left the chat
"""

def ex8_server():
    raise NotImplementedError('Exercise 8 (server): write your code here')


def ex8_client(name, *messages):
    raise NotImplementedError('Exercise 8 (client): write your code here')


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

def ex9():
    raise NotImplementedError('Exercise 9: write your code here')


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

def ex10_client(name):
    raise NotImplementedError('Exercise 10 (client): write your code here')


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
How would you avoid losing them in the lab? (README 3.10)
Think: why must the ChatSimulator acquire the same semaphore as the handler?
"""

def ex11():
    raise NotImplementedError('Exercise 11: write your code here')


"""Write Code - Exercise 12: CTRL+C closes every connection.
Server, ex12_server(): copy your exercise 8 server. Keep the listening socket in a global,
and register a SIGINT handler that:
  1. prints 'Shutting down the server...'
  2. copies the list of client sockets (holding clients_sem), then for each one calls
     shutdown(socket.SHUT_RDWR) and close(), each inside try/except OSError
  3. closes the listening socket
  4. prints 'Closed N client connection(s) and the server socket. Bye!' and sys.exit(0)
  Why shutdown() before close()? close() alone does NOT wake up a thread blocked in recv()
  on Linux; shutdown() does (recv returns b''). (README 3.11)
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

def ex12_server():
    raise NotImplementedError('Exercise 12 (server): write your code here')


def ex12_client(name):
    raise NotImplementedError('Exercise 12 (client): write your code here')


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
