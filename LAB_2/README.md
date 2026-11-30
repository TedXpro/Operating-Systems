# Lab 2 — The Socket Chat Room

Build a multi-user chat room in Python. You write a **server** that many **clients** connect to over TCP sockets.

* **`server.py`**:
  * accepts clients and tracks who is connected
  * relays every message to the other users
  * backs up the conversation every 30 seconds
  * closes everything cleanly on `CTRL+C`
* **`client.py <name>`**:
  * joins the room and shows who is already there
  * prints incoming messages the moment they arrive
  * lets you keep typing and sending messages

Starter code is in [`base_project/`](base_project/) (`server.py` and `client.py`). The course examples it builds on are [`Slides/server(1).py`](../Slides/server(1).py), [`Slides/client.py`](../Slides/client.py) and Session 6 (*Inter-process communication*).

## Contents

1. [Grading rubric (100 pts)](#1-grading-rubric-100-pts)
2. [Concept map: what each criterion needs](#2-concept-map-what-each-criterion-needs)
3. [Concept guide](#3-concept-guide)
4. [Practice exercises](#4-practice-exercises)
5. [Running on Windows (Docker, several terminals)](#5-running-on-windows-docker-several-terminals)

---

## 1. Grading rubric (100 pts)

| # | Criterion | Side | Max | What *Excellent* requires |
| :-: | :--- | :--- | :-: | :--- |
| 1 | Error handling | Both | 5 | When a socket breaks while sending, or a client connects while the server is down, the app shuts down gracefully with a descriptive message. |
| 2 | Server: data back-up | Server | 10 | The server backs up the conversation **every 30 seconds**. |
| 3 | Connection closing | Both | 5 | `CTRL+C` closes **all** open connections, on both the server and the client. |
| 4 | Server: client connects | Server | 15 | All 3 features of **section 5** of *Server application* work. |
| 5 | Server: client disconnects | Server | 15 | All 3 features of **section 6** of *Server application* work. |
| 6 | Server: message broadcast | Server | 15 | New messages reach the **other** users, **preceded by the sender's name**. |
| 7 | Client: room joining | Client | 10 | On joining, the console shows **who is connected**. |
| 8 | Client: message displaying | Client | 15 | A message from the server is printed **instantly**. |
| 9 | Client: message sending | Client | 10 | The user can **constantly** type and send new messages. |
| | **Total** | | **100** | Server only: 55 · Client only: 35 · Both: 10 |

**Sections 5 and 6 of *Server application*** (summarised from the lab statement, which is not in this repo; check the exact wording in the handout):

* **Section 5, a client connects:**
  1. Print in the server console the address of the client that joined.
  2. Send the new client the names of the users already connected.
  3. Tell the connected users that client *Y* joined.
* **Section 6, a client disconnects:**
  1. Print in the server console the name of the client that left.
  2. Close its connection properly.
  3. Tell the remaining users that client *Y* left.

### Full level descriptions

"—" marks a level that is *NA* in the rubric.

<details>
<summary><b>1. Error handling (5)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 5 | Connection errors are handled perfectly by gracefully shutting down the application and showing a descriptive message when sockets break while sending data or clients try to connect to the server when it is not running. |
| Satisfactory | — | NA |
| Unsatisfactory | 2 | Some connection errors are handled. |
| Poor | 0 | No connection errors are handled. |

</details>

<details>
<summary><b>2. Server: data back-up (10)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 10 | The server backs-up the conversation every 30 seconds. |
| Satisfactory | — | NA |
| Unsatisfactory | — | NA |
| Poor | 0 | Not implemented / not working. |

</details>

<details>
<summary><b>3. Connection closing (5)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 5 | Server and client close all open connections when terminating the application(s) with the CTRL + C command. |
| Satisfactory | — | NA |
| Unsatisfactory | 2 | Server and client close some open connections when terminating the application(s) with the CTRL + C command. |
| Poor | 0 | Server and client do not close open connections when terminating the application(s) with the CTRL + C command. |

</details>

<details>
<summary><b>4. Server: client connects (15)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 15 | All 3 features described in section 5 of "Server application" work properly. |
| Satisfactory | 6 | 2 of the 3 features described in section 5 of "Server application" work properly. |
| Unsatisfactory | 3 | 1 of the 3 features described in section 5 of "Server application" work properly. |
| Poor | 0 | None of the 3 features described in section 5 of "Server application" work properly. |

</details>

<details>
<summary><b>5. Server: client disconnects (15)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 15 | All 3 features described in section 6 of "Server application" work properly. |
| Satisfactory | 6 | 2 of the 3 features described in section 6 of "Server application" work properly. |
| Unsatisfactory | 3 | 1 of the 3 features described in section 6 of "Server application" work properly. |
| Poor | 0 | None of the 3 features described in section 6 of "Server application" work properly. |

</details>

<details>
<summary><b>6. Server: message broadcast (15)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 15 | The server broadcasts new user messages to the other connected users. |
| Satisfactory | — | NA |
| Unsatisfactory | 6 | The server broadcasts new user messages to the other connected users, but messages are not preceded by sender's name. |
| Poor | 0 | Not implemented / not working. |

</details>

<details>
<summary><b>7. Client: room joining (10)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 10 | When joining the room, the client application shows in the console who are the connected people. |
| Satisfactory | — | NA |
| Unsatisfactory | — | NA |
| Poor | 0 | Not implemented / not working. |

</details>

<details>
<summary><b>8. Client: message displaying (15)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 15 | When receiving a new message from the server, it is instantly printed in the console. |
| Satisfactory | — | NA |
| Unsatisfactory | 6 | Server messages are displayed in the console, but not instantly. |
| Poor | 0 | Not implemented / not working. |

</details>

<details>
<summary><b>9. Client: message sending (10)</b></summary>

| Level | Pts | Description |
| :--- | :-: | :--- |
| Excellent | 10 | The client application allows for constantly typing and sending new messages. |
| Satisfactory | — | NA |
| Unsatisfactory | 4 | The client application allows for typing and sending new messages, but not constantly. |
| Poor | 0 | Not implemented / not working. |

</details>

### Where points are lost

* **Criteria 8 and 9 (worth 9 + 6 points).** A single-threaded client that does `input()` → `send()` → `recv()` in one loop only shows messages after *you* press Enter. That is "not instantly". It also can't send again until a reply arrives, which is "not constantly". The client needs a **separate receiving thread** ([§3.8](#38-the-client-must-do-two-things-at-once)).
* **Criterion 6 (9 points).** Forgetting the `"Alice: "` prefix drops broadcast from 15 to 6.
* **Criterion 3.** A `SIGKILL` in the `CTRL+C` handler (as in `ClassCodes/example_1.py`) ends the process *without* closing anything. The handler must close the sockets itself ([§3.11](#311-ctrlc-closing-everything)).
* **Criterion 2.** `signal.alarm(30)` fires **once**. The handler has to call `signal.alarm(30)` again, or you only get one backup ([§3.10](#310-backing-up-the-conversation-every-30-s)).

---

## 2. Concept map: what each criterion needs

| # | Criterion | Concepts | Guide | Practice |
| :-: | :--- | :--- | :-: | :-: |
| 1 | Error handling | `ConnectionRefusedError`, `BrokenPipeError`, `ConnectionResetError`, `OSError`; `recv() == b''`; `sys.exit(1)` with a message | [3.12](#312-error-handling-cheat-sheet) | 4, 5 |
| 2 | Data back-up | `SIGALRM` + `signal.alarm()` re-arming; `Semaphore` around the shared history; appending to a file | [3.9](#39-signals-in-a-program-with-threads), [3.10](#310-backing-up-the-conversation-every-30-s) | 11 |
| 3 | Connection closing | `SIGINT` handler; `shutdown()` + `close()`; keeping a registry of open sockets | [3.11](#311-ctrlc-closing-everything) | 12 |
| 4 | Client connects | `socket` / `bind` / `listen` / `accept`; one thread per client; shared registry; "first message = name" protocol | [3.2](#32-sockets-the-server-and-client-recipe), [3.5](#35-one-thread-per-client)–[3.7](#37-a-protocol-for-the-chat) | 2, 6, 7 |
| 5 | Client disconnects | `recv()` returns `b''`; `try` / `finally` cleanup; removing from the registry under the semaphore | [3.2](#32-sockets-the-server-and-client-recipe), [3.6](#36-shared-state-and-the-semaphore) | 3, 7 |
| 6 | Broadcast | Loop over the *other* sockets; `sendall`; `"name: "` prefix; skipping dead sockets | [3.6](#36-shared-state-and-the-semaphore), [3.7](#37-a-protocol-for-the-chat) | 8 |
| 7 | Room joining | Client sends its name, then receives and prints the user list | [3.7](#37-a-protocol-for-the-chat) | 7, 10 |
| 8 | Message displaying | Receiver **thread** + `print(..., flush=True)` | [3.8](#38-the-client-must-do-two-things-at-once) | 9, 10 |
| 9 | Message sending | `input()` loop in the main thread, running alongside the receiver | [3.8](#38-the-client-must-do-two-things-at-once) | 9, 10 |

---

## 3. Concept guide

### 3.1 The big picture

```text
                       ┌───────────────────────── server.py (1 process) ──────────────────────────┐
                       │                                                                          │
  client.py Alice ◄────┼──► ClientThread(Alice) ─┐                                                │
  client.py Bob   ◄────┼──► ClientThread(Bob)   ─┼──►  clients  {name: socket}  ┐ guarded by      │
  client.py Carol ◄────┼──► ClientThread(Carol) ─┘     history  [messages]      ┘ Semaphore(1)    │
                       │                                                                          │
                       │ main thread: while True: accept() → start a ClientThread                 │
                       │ SIGALRM every 30 s → append history to the backup file                   │
                       │ SIGINT (CTRL+C)    → close every client socket + the server socket       │
                       │                                                                          │
                       └──────────────────────────────────────────────────────────────────────────┘

  client.py (1 process, 2 threads)
     main thread:      while True: text = input()   → sock.sendall(text)      (criterion 9)
     receiver thread:  while True: data = sock.recv() → print(data)            (criterion 8)
```

Everything in this lab is something you already used, applied to sockets:

* threads (`Thread` subclasses, `start`, `join`, daemon threads)
* mutual exclusion (`Semaphore(1)`)
* signals (`SIGINT`, `SIGALRM`, `signal.alarm`, `os.kill`)

### 3.2 Sockets: the server and client recipe

Session 6 gives the steps. A **socket** is an IP address plus a port. `AF_INET` means IPv4, and `SOCK_STREAM` means TCP.

| Server | Client |
| :--- | :--- |
| 1. `s = socket.socket(AF_INET, SOCK_STREAM)` | 1. `c = socket.socket(AF_INET, SOCK_STREAM)` |
| 2. `s.bind(('', PORT))`: become discoverable on a port | 2. `c.connect(('127.0.0.1', PORT))` |
| 3. `s.listen(4)`: queue up to 4 pending connection requests | 3. `c.sendall(...)` / `c.recv(1024)` |
| 4. `c_sock, address = s.accept()`: **blocks** until a client arrives | 4. `c.close()` |
| 5. `c_sock.sendall(...)` / `c_sock.recv(1024)` | |
| 6. `c_sock.close()` | |

```python
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)   # see note below
s.bind(('', 5432))        # '' = every network interface of this machine
s.listen(4)

c_sock, address = s.accept()     # address is a tuple like ('127.0.0.1', 51234)
data = c_sock.recv(1024)         # waits until data arrives; returns at most 1024 bytes
```

Things to know:

* **`accept()` returns a new socket for each client.** The original socket `s` only keeps listening. You talk to the client through `c_sock`.
* **`recv(1024)` blocks** until data arrives, then returns *up to* 1024 bytes.
* **`recv()` returning `b''` (empty bytes) means the other side closed the connection.** This is how the server notices that a client left (criterion 5), and how a client notices that the server is gone.
* **Use `sendall()`, not `send()`.** `send()` may send only part of the data. `sendall()` keeps going until everything is sent, or raises an exception.
* **`SO_REUSEADDR`.** When you stop the server and restart it straight away, `bind()` can fail with `OSError: [Errno 98] Address already in use`. The old connections linger in the `TIME_WAIT` state for a while. Setting `SO_REUSEADDR` *before* `bind()` fixes this. This was checked in Linux: without it, the restart failed; with it, the restart worked.

### 3.3 Sockets carry bytes, not strings

```python
data = 'Hello, José!'.encode('utf-8')   # str   → bytes   before sendall()
text = data.decode('utf-8')             # bytes → str     after recv()
```

* The starter code uses `'ascii'`. If anybody types a non-ASCII character (`é`, `ñ`, `¿`), `encode('ascii')` raises `UnicodeEncodeError` and the client crashes. Use `'utf-8'` on **both** sides.
* `b''` is falsy, so `if not data:` is the usual "connection closed" check.

### 3.4 TCP is a stream, not a list of messages

The slides warn that `recv` "might not read all the bytes" and that "we cannot know how many bytes we actually need to read". The reverse is also true: **two `sendall` calls can arrive in a single `recv`**. In a test, a client sent `message 1`, `message 2` and `message 3` with no pause in between, and the server's one `recv()` returned `b'message 1message 2message 3'`.

What this means for the chat:

* **End every server → client message with `'\n'`.** The client prints whatever arrives with `print(text, end='')`. Merged messages still appear on separate lines.
* **Use the protocol as a synchronisation point.** The client sends its name, then **waits for the user list** before it lets the user type ([§3.7](#37-a-protocol-for-the-chat)). The server therefore receives the name on its own, never glued to the first message.
* **The slides' general solutions** are fixed-length messages, or a length header in front of each message. A newline delimiter with a line buffer is a third option, practised in bonus Exercise 13.

### 3.5 One thread per client

`accept()` and `recv()` both block. With a single thread, the server would be stuck talking to one client while the others wait. That is what the starter server does. The fix, already sketched in `Slides/server(1).py`:

```python
class ClientThread(Thread):
    def __init__(self, c_socket, address):
        super().__init__(daemon=True)     # REQUIRED, or start() raises RuntimeError
        self.c_socket = c_socket
        self.address = address

    def run(self):
        ...   # talk to this one client until it disconnects

while True:                               # main thread: only accepts
    c_socket, address = s_socket.accept()
    ClientThread(c_socket, address).start()
```

* **Forgetting `super().__init__()`** gives `RuntimeError: thread.__init__() not called`.
* **Methods need `self`.** `def run_server():` inside a class fails as soon as you call it on an object.
* **`daemon=True`** means the thread won't keep the process alive when the main thread exits. You want that for client threads, so `CTRL+C` can end the server.

### 3.6 Shared state and the semaphore

Every client thread reads and changes the same objects:

* `clients`: who is connected (a `dict` mapping name to socket is handy)
* `history`: the conversation, for the backup

That is a **critical region**, the same as `total_earnings` in Lab 1. Protect it with a `Semaphore(1)`:

```python
clients = {}                      # name -> socket
clients_sem = Semaphore(1)

clients_sem.acquire()
clients[name] = c_socket          # add / remove / iterate only while holding it
clients_sem.release()
```

Rules of thumb:

* **Hold the semaphore for the whole "read the list, then act on it" step.** For example: build the user list, notify the others, *then* add the new client. Otherwise someone can join or leave in between.
* **For this lab, broadcasting while holding the semaphore is fine and simplest.** Messages are tiny, it keeps the order identical for everyone, and the history matches what people saw.
* **One dead client must not stop a broadcast.** Wrap each `sendall` in `try` / `except OSError`. That client's own thread will notice the disconnect and clean up.
* **Use `try` / `finally` in `run()`.** The "remove me, close my socket, tell the others" code then runs however the loop ends.

### 3.7 A protocol for the chat

Both programs must agree on who sends what, and when. A simple protocol that covers criteria 4 to 7:

```text
 Alice (client)                         Server (Alice's thread)                    Bob, Carol
      │  connect()                              │                                       │
      │ ───────────────────────────────────────►│ accept() → start ClientThread         │
      │  sendall("Alice")                       │                                       │
      │ ───────────────────────────────────────►│ name = recv()                         │
      │                                         │ print "('127.0.0.1', 51234) joined as Alice"   §5.1
      │  "Connected users: Bob, Carol\n"        │                                       │
      │ ◄───────────────────────────────────────│ (or "You are the first one here")     §5.2 → criterion 7
      │                                         │ "Alice joined the chat\n" ───────────►│ §5.3
      │  sendall("hi!")                         │                                       │
      │ ───────────────────────────────────────►│ recv() → "hi!"                        │
      │                                         │ "Alice: hi!\n" ──────────────────────►│ criterion 6 (not back to Alice)
      │  CTRL+C → close()                       │                                       │
      │ ───────────────────────────────────────►│ recv() == b''                          │
      │                                         │ print "Alice left"                    │ §6.1
      │                                         │ remove + close(Alice's socket)        │ §6.2
      │                                         │ "Alice left the chat\n" ─────────────►│ §6.3
```

### 3.8 The client must do two things at once

The client has to wait for **two** things:

* the keyboard: `input()` blocks
* the server: `recv()` blocks

One thread can only block on one of them. So the client gets two threads, like [`ClassCodes/printer_thread.py`](../ClassCodes/printer_thread.py), where a thread prints while `input()` waits:

```python
class Receiver(Thread):                         # criterion 8: prints the moment data arrives
    def __init__(self, sock):
        super().__init__(daemon=True)
        self.sock = sock

    def run(self):
        while True:
            data = self.sock.recv(1024)
            if not data:
                ...                             # server is gone (see §3.11)
            print(data.decode('utf-8'), end='', flush=True)

# main thread                                   # criterion 9: you can always type again
Receiver(c_socket).start()
while True:
    text = input()
    c_socket.sendall(text.encode('utf-8'))
```

* **`flush=True`** (or `python -u`) makes the text appear *now*. Without a terminal, for example when output is piped, or when printing with `end=''`, Python may buffer the output, and messages look "not instant".
* **`sys.exit()` inside a thread only ends that thread**, not the program (checked in a test). When the receiver sees the server is gone, it has to end the whole process. Two ways:
  * `os.kill(os.getpid(), signal.SIGINT)`: re-uses your `CTRL+C` clean-up path in the main thread. Tested: it interrupts a waiting `input()`.
  * `os._exit(1)`: exits immediately, with no clean-up.
* **Cosmetics.** An incoming message can print in the middle of a line you're typing. That is normal for a console chat and is not graded.

### 3.9 Signals in a program with threads

Rules that matter here:

1. **Python always runs signal handlers in the main thread**, whichever thread was running when the signal came.
2. **A main thread blocked in `accept()`, `input()`, `sleep()` or `signal.pause()` is interrupted.** The handler runs, then the blocking call carries on, unless the handler raised or called `sys.exit()`. In a test, `SIGALRM` fired twice while the server sat in `accept()`, and `accept()` still worked afterwards.
3. **`signal.alarm(n)` is one-shot.** Re-arm it inside the handler, as in [`ClassCodes/example_2.py`](../ClassCodes/example_2.py).
4. **A handler must never wait for something the main thread is holding.** The handler runs *inside* the main thread. If the main thread was holding `history_sem` when the signal arrived, a handler calling `history_sem.acquire()` deadlocks.
   * Keep the main thread out of critical regions: it should only `accept()` and start threads.
   * In the `CTRL+C` handler, `acquire(timeout=1)` guards against the rare case of `SIGINT` arriving while the backup handler holds the semaphore.
5. **`SIGALRM`, `signal.alarm`, `signal.pause` and `SIGKILL` don't exist on Windows.** Run the lab in Docker ([§5](#5-running-on-windows-docker-several-terminals)).

### 3.10 Backing up the conversation every 30 s

```python
signal.signal(signal.SIGALRM, backup_handler)
signal.alarm(30)                      # first backup in 30 s

def backup_handler(signum, frame):
    # 1. take the messages out of the shared list    (while holding the semaphore)
    # 2. append them to the backup file              (open(..., 'a'), one line each)
    # 3. signal.alarm(30)                            (re-arm, or this was the last backup)
```

Two valid designs:

* **Append only what's new** (what the starter's comment suggests). Keep a `pending` list, move its contents to the file, then clear it. The file grows with no duplicates.
* **Rewrite the whole file** with `open(..., 'w')` every time, from a `history` list you never clear. Simpler, but memory grows.

Other things to decide:

* Store joins and leaves too, and timestamps (`time.strftime('%H:%M:%S')`), so the backup reads like the real conversation.
* Run one last backup in the `CTRL+C` handler, so the final 0–29 seconds aren't lost.
* Every thread that appends a message must hold the same semaphore as the handler. Otherwise a message added between "write" and "clear" disappears.

### 3.11 CTRL+C: closing everything

`CTRL+C` sends `SIGINT`. You have two ways to react:

* `signal.signal(signal.SIGINT, handler)`, like the starter, or
* `try` / `except KeyboardInterrupt` around the main loop (Python's default `SIGINT` behaviour).

Either way, do the clean-up yourself. **Don't** finish with `os.kill(os.getpid(), signal.SIGKILL)`: `SIGKILL` can't be caught, so nothing gets closed.

**Server**

1. Copy the list of client sockets, holding the semaphore.
2. For each one: `sock.shutdown(socket.SHUT_RDWR)`, then `sock.close()`, each inside `try` / `except OSError`.
3. Close the listening socket.
4. Optionally, run a last backup.
5. Print a goodbye and `sys.exit(0)`.

**Client**

1. `shutdown` + `close` its socket.
2. Print a goodbye and `sys.exit(0)`.

Why **`shutdown()` before `close()`**? Each client thread is blocked in `recv()`.

* On Linux, `close()` alone does **not** wake up a thread blocked in `recv()` on that socket. In a test, the thread stayed blocked.
* `shutdown(SHUT_RDWR)` wakes it immediately: `recv()` returns `b''`. It also sends the end-of-connection to the other side right away, so every client sees `b''` and can print "Server closed the connection".

**Who closed the socket?** When the client's own `CTRL+C` handler closes the socket, its receiver thread also sees `b''`. It must not think the *server* left. A global flag such as `leaving = True`, set at the start of the handler and checked by the receiver, tells the two cases apart. The server has the same issue: a `shutting_down` flag lets client threads skip the "X left the chat" notifications during shutdown.

### 3.12 Error-handling cheat sheet

```text
OSError                      (socket.error is just another name for OSError)
 └── ConnectionError
      ├── ConnectionRefusedError   connect() to a port nobody is listening on
      ├── ConnectionResetError     the other side vanished abruptly (recv/send)
      ├── BrokenPipeError          sending on a connection the other side has closed
      └── ConnectionAbortedError
```

| Situation | What you see | What to do |
| :--- | :--- | :--- |
| Client starts while the server is down | `connect()` raises `ConnectionRefusedError` | Print `Could not connect to the server at 127.0.0.1:5432. Is it running?` and `sys.exit(1)`. |
| Server starts while another server already uses the port | `bind()` raises `OSError` (`Address already in use`) | Print a clear message and `sys.exit(1)`. |
| The other side closed normally | `recv()` returns `b''` | Server: run the "client left" code. Client: print "server closed" and exit. |
| The other side crashed | `recv()` raises `ConnectionResetError` | Same as `b''`. Catching `OSError` around `recv` covers both. |
| A socket breaks **while sending** | `sendall()` raises `BrokenPipeError` / `ConnectionResetError` | Client: descriptive message, close, exit. Server: skip that client; its thread cleans up. |
| Someone types non-ASCII with `'ascii'` encoding | `UnicodeEncodeError` | Use `'utf-8'` everywhere. |

> **The first send after the peer dies usually "succeeds".**
>
> In a test, the server was killed while a client sent a message every second:
>
> * The client's **next** `sendall()` did not fail. The data just went into the outgoing buffer, and the dead peer answered with a reset.
> * Only the send **after that** raised `BrokenPipeError`.
>
> So in the chat client, the receiver thread's `recv() == b''` usually notices the server is gone first. Handle both places.

### 3.13 Common pitfalls

| Pitfall | Symptom |
| :--- | :--- |
| `Thread` subclass without `super().__init__()` | `RuntimeError: thread.__init__() not called` on `start()` |
| Method without `self` (`def run_server():`) | `TypeError: ... takes 0 positional arguments but 1 was given` |
| A function containing only a comment | `IndentationError`. Put `pass` (or real code) in the body. |
| `signal.alarm(30)` not re-armed in the handler | Only one backup, at second 30 |
| `SIGKILL` at the end of the `CTRL+C` handler | Process dies; nothing is closed (criterion 3) |
| Echoing a message back to its sender | Sender sees their own text twice (criterion 6 says the *other* users) |
| No `"name: "` prefix | Broadcast drops from 15 to 6 points |
| `recv()` in the same loop as `input()` | Messages appear only after you press Enter (criterion 8 → 6 pts) |
| `sys.exit()` inside the receiver thread | Only that thread ends; the client keeps waiting in `input()` |
| Changing `clients` without the semaphore | Rare, random `RuntimeError: dictionary changed size during iteration` |
| Restarting the server without `SO_REUSEADDR` | `OSError: [Errno 98] Address already in use` |
| Running `SIGALRM` code on native Windows | `AttributeError: module 'signal' has no attribute 'SIGALRM'` |

---

## 4. Practice exercises

All exercises are in [`Practices/lab2_practice.py`](../Practices/lab2_practice.py). They work like the Lab 1 drills in [`Practices/main.py`](../Practices/main.py): each one is a *Write Code* prompt with an empty function for you to fill in. Every prompt says what output to expect and how to test it. The practice port is **5555**, so a practice server and your lab server (5432) can run side by side.

| # | Exercise | Run with | Trains criterion |
| :-: | :--- | :--- | :-: |
| 1 | Bytes ↔ strings (warm-up) | `1` | all |
| 2 | Echo server & client | `2 server` · `2 client [text]` | 4 |
| 3 | Detecting a disconnect (`b''`) | `3 server` · `3 client [delay]` | 5 |
| 4 | Server not running / port busy | `4 client` · `4 server` | 1 |
| 5 | Socket breaks while sending | `5 server` · `5 client` | 1 |
| 6 | One thread per client | `6 server` · `6 client` | 4 |
| 7 | Joins & leaves with a shared registry | `7 server` · `7 client <name>` | 4, 5, 7 |
| 8 | Broadcast with the sender's name | `8 server` · `8 client <name> <msg>...` | 6 |
| 9 | Typing while receiving (no sockets) | `9` | 8, 9 |
| 10 | The chat client | `10 client <name>` | 7, 8, 9, 1 |
| 11 | Backup every N seconds (`SIGALRM`) | `11` | 2 |
| 12 | `CTRL+C` closes everything | `12 server` · `12 client <name>` | 3 |
| 13 | *(bonus)* Message framing | `13 server` · `13 client naive\|lines` | robustness |

```bash
cd Practices
python -u lab2_practice.py 2 server          # terminal 1
python -u lab2_practice.py 2 client hello    # terminal 2
```

Each exercise builds on the previous ones. When 7, 8, 10, 11 and 12 work, you have practised every rubric criterion, and the lab is mostly assembling them in `server.py` and `client.py`.

---

## 5. Running on Windows (Docker, several terminals)

The server needs `SIGALRM` / `signal.alarm`, which only exist on Linux and macOS. A chat also needs **several terminals at once**: one server and two or three clients.

**Don't start each one with `run.sh`.** Every `run.sh` call (every `docker run`) creates a **separate container with its own `127.0.0.1`**, so a client in one container can't reach a server in another. This was tested: the client got *Connection refused*. Instead, start **one** named container, then attach more terminals to it.

**Terminal 1**, from the repository root:

```powershell
docker run --rm --init -it --name oslab2 -v "${PWD}:/workspace" -w /workspace python:3.12-slim bash
```

**Terminals 2, 3, 4…** open a shell inside the **same** container:

```powershell
docker exec -it oslab2 bash
```

Then, inside the container shells:

```bash
# practice
cd Practices && python -u lab2_practice.py 7 server
cd Practices && python -u lab2_practice.py 7 client Alice

# the lab itself
cd LAB_2/base_project && python -u server.py
cd LAB_2/base_project && python -u client.py Alice
```

* `--init` lets `CTRL+C` / `SIGKILL` behave normally inside the container. The container is removed when terminal 1 exits.
* Python's `-u` flag turns off output buffering, so prints appear immediately.
* Run **all** the exercises inside the container. Native Windows Python differs in three ways, so its results won't match the prompts:
  * it has no `SIGALRM`
  * `CTRL+C` often can't interrupt a blocked `accept()`
  * `SO_REUSEADDR` and `os.kill` work differently
