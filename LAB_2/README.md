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

Starter code is in [`base_project/`](base_project/) (`server.py` and `client.py`). The course examples it builds on are [`ClassCodes/server.py`](../ClassCodes/server.py), [`ClassCodes/client.py`](../ClassCodes/client.py) and Session 6 (*Inter-process communication*).

## Contents

1. [Grading rubric (100 pts)](#1-grading-rubric-100-pts)
2. [Concept map: what each criterion needs](#2-concept-map-what-each-criterion-needs)
3. [What the slides and class code cover](#3-what-the-slides-and-class-code-cover)
4. [Concept guide](#4-concept-guide)
5. [Practice exercises](#5-practice-exercises)
6. [From Lab 1 to Lab 2: reuse your design](#6-from-lab-1-to-lab-2-reuse-your-design)
7. [Running on Windows (Docker, several terminals)](#7-running-on-windows-docker-several-terminals)

### How to study with this guide

1. **Read §1–§2** to know what is graded and which concepts each criterion needs.
2. **Read §3** to connect the slides and the class code to the lab.
3. **Read §4**, the concept guide. Each subsection explains one idea the lab needs.
4. **Do the exercises in §5 in order** (1 → 12; 13 is a bonus). Set up Docker first, as in §7.
5. **Build the lab with §6.** It maps your Lab 1 design (the `Store` class, the threads and `print_sem`) onto `server.py` and `client.py`.
6. **Check the lab statement.** It's not in this repo, and wherever it differs from this guide (file names, message formats, the wording of sections 5 and 6), the handout wins.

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

* **Criteria 8 and 9 (worth 9 + 6 points).** A single-threaded client that does `input()` → `send()` → `recv()` in one loop only shows messages after *you* press Enter. That is "not instantly". It also can't send again until a reply arrives, which is "not constantly". The client needs a **separate receiving thread** ([§4.8](#48-the-client-must-do-two-things-at-once)).
* **Criterion 6 (9 points).** Forgetting the `"Alice: "` prefix drops broadcast from 15 to 6.
* **Criterion 3.** A `SIGKILL` in the `CTRL+C` handler (as in `ClassCodes/example_1.py`) ends the process *without* closing anything. The handler must close the sockets itself ([§4.11](#411-ctrlc-closing-everything)).
* **Criterion 2.** `signal.alarm(30)` fires **once**. The handler has to call `signal.alarm(30)` again, or you only get one backup ([§4.10](#410-backing-up-the-conversation-every-30-s)).

---

## 2. Concept map: what each criterion needs

| # | Criterion | Concepts | Guide | Practice |
| :-: | :--- | :--- | :-: | :-: |
| 1 | Error handling | `ConnectionRefusedError`, `BrokenPipeError`, `ConnectionResetError`, `OSError`; `recv() == b''`; `sys.exit(1)` with a message | [4.12](#412-error-handling-cheat-sheet) | 4, 5 |
| 2 | Data back-up | `SIGALRM` + `signal.alarm()` re-arming; `Semaphore` around the shared history; appending to a file | [4.9](#49-signals-in-a-program-with-threads), [4.10](#410-backing-up-the-conversation-every-30-s) | 11 |
| 3 | Connection closing | `SIGINT` handler; `shutdown()` + `close()`; keeping a registry of open sockets | [4.11](#411-ctrlc-closing-everything) | 12 |
| 4 | Client connects | `socket` / `bind` / `listen` / `accept`; one thread per client; shared registry; "first message = name" protocol | [4.2](#42-sockets-the-server-and-client-recipe), [4.5](#45-one-thread-per-client)–[4.7](#47-a-protocol-for-the-chat) | 2, 6, 7 |
| 5 | Client disconnects | `recv()` returns `b''`; `try` / `finally` cleanup; removing from the registry under the semaphore | [4.2](#42-sockets-the-server-and-client-recipe), [4.6](#46-shared-state-and-the-semaphore) | 3, 7 |
| 6 | Broadcast | Loop over the *other* sockets; `sendall`; `"name: "` prefix; skipping dead sockets | [4.6](#46-shared-state-and-the-semaphore), [4.7](#47-a-protocol-for-the-chat) | 8 |
| 7 | Room joining | Client sends its name, then receives and prints the user list | [4.7](#47-a-protocol-for-the-chat) | 7, 10 |
| 8 | Message displaying | Receiver **thread** + `print(..., flush=True)` | [4.8](#48-the-client-must-do-two-things-at-once) | 9, 10 |
| 9 | Message sending | `input()` loop in the main thread, running alongside the receiver | [4.8](#48-the-client-must-do-two-things-at-once) | 9, 10 |

---

## 3. What the slides and class code cover

### 3.1 Session by session

| Session | Topics | Used in Lab 2? | Where in this guide |
| :--- | :--- | :--- | :--- |
| 1 & 2: Introduction to OS | what an OS is, computer architecture, binary, the CPU, compilation | No | — |
| 3: Program, process and thread | program vs process vs thread, process states, process and thread context, OS signals (`SIGINT`, `SIGKILL`, `SIGTERM`, `SIGALRM`), signals / fork / threads in Python | **Yes**: threads, the Blocked state, every signal the lab uses | §3.3, §4.5, §4.9–§4.11 |
| 4: Synchronization | sharing the CPU, critical region, mutual exclusion, semaphores, active waits | **Yes**: semaphores around shared data, no active waits | §3.3, §4.6 |
| 6: Inter-process communication | IPC mechanisms, sockets in depth (bytes, `sendall`, `recv` and its challenges), the server and client steps | **Yes**: the core of the lab | §3.2, §3.4, §4.2–§4.4 |
| 7: Process scheduling | multiprogramming, long / medium / short-term schedulers, FCFS, SJF, LJF, priority, round robin, SRTF, LRTF | No: the lab code doesn't schedule anything | — |
| 9: Memory management | RAM, fragmentation, partitioning, paging, heap and stack | Only one idea: what threads share | §3.3 |

There are no Session 5 or 8 decks in `Slides/`. You don't need Sessions 1–2, 7 and most of 9 to write the lab, but they're still part of the course, so study them from the slides.

### 3.2 IPC mechanisms (Session 6, first part)

Processes don't see each other's memory, so the OS offers ways for them to communicate:

| Mechanism | What is sent | Who can use it | Notes from the slides |
| :--- | :--- | :--- | :--- |
| Shared memory | Nothing is "sent": processes read and write a shared region | Any process on the same machine | Fastest form of IPC; signals must be used to synchronise |
| Pipes | Stream of bytes | Parent–child processes | Two buffers: one for writing, one for reading |
| Message queues | Messages that live in a queue until they're read | Any process, wherever it runs | Asynchronous; messages have a priority; used to decouple microservices |
| Sockets | Stream of bytes | Any process, wherever it runs | A socket is an IP address + a port; one server, many clients |

The slides' socket facts:

* Sockets are a **synchronous** way of communicating.
* They work between processes on **any machine and any platform**. "Local" sockets use the same code.
* An **INET** socket is built on IPv4.
* A **STREAM** socket uses TCP.
* There is always a receiver (the **server**) and multiple senders (the **clients**).

Why sockets for the chat:

* The clients are independent processes, not children of the server, so pipes are out.
* They could run on other machines, so shared memory is out.

Inside the server it's the opposite. Its threads *do* share memory, which is why the semaphores are needed (§3.3).

### 3.3 Processes, threads and states (Sessions 3, 4 and 9)

**The chat in Session 3 terms.**

* The chat is **several processes**: one server, plus one per client. They talk only through sockets.
* Each process has **several threads**:
  * the server has its main thread (`accept()`) plus one thread per client
  * the client has its main thread (`input()`) plus the receiver
* Threads have no parent–child hierarchy. **When a process ends, all its threads end.** That's why a killed process, or `os._exit()`, stops every thread, and why daemon threads die with the process.

**What threads share (Session 9).** Each thread has its own **stack**, so local variables inside `run()` (such as `data` or `name`) belong to that thread only. The **data** area (global variables) and the **heap** (the objects they point to, such as the `clients` dict and the `history` list) are shared by every thread in the process. Shared memory means a critical region, which needs a semaphore (Session 4, §4.6).

**Process states (Session 3).** A process moves through New → Ready → Running → Blocked → Terminated. Every waiting call in the lab puts the thread in the **Blocked** state, where it uses no CPU until its event happens:

| Call | Blocked until |
| :--- | :--- |
| `accept()` | a client connects |
| `recv()` | data arrives, or the other side closes the connection |
| `input()` | the user presses Enter |
| `Semaphore.acquire()` | another thread calls `release()` |
| `time.sleep(n)` / `signal.pause()` | time passes / a signal arrives |

Session 3 also says *"OS signals can awake processes, making them transition from a blocked to a running state."* That is how `SIGINT` and `SIGALRM` reach a server sitting in `accept()` (§4.9).

**No active waits (Session 4).** Never wait with a loop that keeps checking a value, such as `while not done: pass`. It burns CPU doing nothing.

* `example_1.py` and `example_2.py` use `while True: pass`, but only to keep a demo alive.
* In the lab, the main thread always waits *inside* a blocking call: `accept()` on the server, `input()` on the client.
* If you ever need to just wait, use `signal.pause()` or `join()`.
* Lab 1 forbade active waits; keep the habit.

**`SIGTERM` (Session 3)** is the catchable "please terminate" signal: `kill <pid>` and `docker stop` send it. It's not graded, but registering your `CTRL+C` clean-up handler for `SIGTERM` as well takes one line.

**Mutual exclusion (Session 4).** `var = var + 1` is several CPU steps, and another thread can run between them. The chat has the same root cause: one thread adds `clients[name] = sock` while another loops over `clients` to broadcast. The result is a lost update, or `RuntimeError: dictionary changed size during iteration`.

### 3.4 The class code, file by file

| File in `ClassCodes/` | What it shows | Where it goes in Lab 2 |
| :--- | :--- | :--- |
| `example_1.py` | `SIGINT` handler that then sends itself `SIGKILL` | The `CTRL+C` pattern. In the lab, close the sockets instead of `SIGKILL` (§4.11). |
| `example_2.py` | `SIGALRM` handler that re-arms `signal.alarm(2)` | The 30 s backup (§4.10) |
| `thread_as_class.py` | `Thread` subclass with `super().__init__(name=...)` | `ClientThread` on the server, `Receiver` on the client |
| `thread_as_target_func.py` | `Thread(target=func, args=(...))` | What `server.py` below uses |
| `joining_multiple_threads.py` | Start all threads, *then* join them all | Lab 1's `simulate()`. The chat server never joins: it runs until `CTRL+C`, so its threads are daemon threads. |
| `mutual_exclusion.py` | Race condition on a shared counter | Why `clients` and `history` need a semaphore |
| `printer_thread.py` | A thread prints while `input()` waits | The client's receiver thread (§4.8) |
| `server.py` + `client.py` | One TCP exchange, one thread per client | The skeleton of the lab (below) |

#### `ClassCodes/server.py`: what to keep, what to change

```python
def handle_client(c_socket):
    print(f'Client on address {address} connected')   # ① `address` is not a parameter
    msg = c_socket.recv(1024)                          # ② one recv(), then it's over
    if msg == b'':
        # Error
        pass                                           # ③ socket never closed
    else:
        msg = msg.decode('ascii')
        print(f'Client on address {address} sent: {msg}')
        c_socket.send('Bye client'.encode('ascii'))    # ④ send(), not sendall()
        c_socket.close()

    while True:                                        # (in __main__)
        c_socket, address = s_socket.accept()
        Thread(target=handle_client, args=(c_socket,)).start()
```

**Keep:** the `accept()` loop that starts one thread per client. That is the heart of criterion 4.

**Change:**

1. **① `address` is read from the global variable that the main loop assigns.** If a second client connects before the first thread reaches its `print`, the first thread prints the *second* client's address. That's a race on shared data: rare, but real. Pass it in with `args=(c_socket, address)`, or store it on a `ClientThread`, like Lab 1's `CustomerThread` stored `customer`.
2. **② The chat keeps the connection open.** Loop on `recv()` until it returns `b''`.
3. **③ The `# Error` branch must clean up.** Close the socket, and in the lab, run the "client left" code (criterion 5).
4. **④ Use `sendall()`** (§4.2). Also switch `'ascii'` to `'utf-8'` (§4.3), and set `SO_REUSEADDR` before `bind()` (§4.2).

#### `ClassCodes/client.py`: what to keep, what to change

```python
    c_socket.connect((ADDRESS, PORT))         # ① outside the try: server down → traceback
    print('Connected to server on address', ADDRESS)

    try:
        c_socket.sendall('Hello server'.encode('ascii'))
    except socket.error:
        pass                                  # ② the error is swallowed silently
    else:
        response = c_socket.recv(1024)        # ③ receives only after sending
        if response == b'':
            # Error
            pass                              # ④ socket never closed
        else:
            print('Server sent:', response.decode('ascii'))
            c_socket.close()
```

**Keep:** `try` / `except socket.error` around sending. `socket.error` is `OSError`, the right exception to catch.

**Change:**

1. **① Put `connect()` inside a `try`** and handle `ConnectionRefusedError` with a descriptive message and `sys.exit(1)` (criterion 1, Exercise 4).
2. **② Don't `pass`.** Print what went wrong, close the socket and exit (criterion 1).
3. **③ "Send, then receive" is the single-threaded pattern that loses points on criteria 8 and 9.** The chat needs a receiver thread (§4.8).
4. **④ Close the socket on every path.**

#### What `base_project/` adds

* `client.py` reads the user's name from the command line (`python client.py Alice`) and exits with a message if it's missing. Keep this.
* The original `server.py` is the class server **without** threads, so it serves one client at a time. Turning it into a `Server` class with a `ClientThread` per client is the first step (§6).

---

## 4. Concept guide

### 4.1 The big picture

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

### 4.2 Sockets: the server and client recipe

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

### 4.3 Sockets carry bytes, not strings

```python
data = 'Hello, José!'.encode('utf-8')   # str   → bytes   before sendall()
text = data.decode('utf-8')             # bytes → str     after recv()
```

* The starter code uses `'ascii'`. If anybody types a non-ASCII character (`é`, `ñ`, `¿`), `encode('ascii')` raises `UnicodeEncodeError` and the client crashes. Use `'utf-8'` on **both** sides.
* `b''` is falsy, so `if not data:` is the usual "connection closed" check.

### 4.4 TCP is a stream, not a list of messages

The slides warn that `recv` "might not read all the bytes" and that "we cannot know how many bytes we actually need to read". The reverse is also true: **two `sendall` calls can arrive in a single `recv`**. In a test, a client sent `message 1`, `message 2` and `message 3` with no pause in between, and the server's one `recv()` returned `b'message 1message 2message 3'`.

What this means for the chat:

* **End every server → client message with `'\n'`.** The client prints whatever arrives with `print(text, end='')`. Merged messages still appear on separate lines.
* **Use the protocol as a synchronisation point.** The client sends its name, then **waits for the user list** before it lets the user type ([§4.7](#47-a-protocol-for-the-chat)). The server therefore receives the name on its own, never glued to the first message.
* **The slides' general solutions** are fixed-length messages, or a length header in front of each message. A newline delimiter with a line buffer is a third option, practised in bonus Exercise 13.

### 4.5 One thread per client

`accept()` and `recv()` both block. With a single thread, the server would be stuck talking to one client while the others wait. That is what the starter server does. The fix, already sketched in [`ClassCodes/server.py`](../ClassCodes/server.py):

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

### 4.6 Shared state and the semaphore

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

### 4.7 A protocol for the chat

Both programs must agree on who sends what, and when. A simple protocol that covers criteria 4 to 7. *handout 5.x / 6.x* are the features of sections 5 and 6 of *Server application* (§1):

```text
 Alice (client)                         Server (Alice's thread)                    Bob, Carol
      │  connect()                              │                                       │
      │ ───────────────────────────────────────►│ accept() → start ClientThread         │
      │  sendall("Alice")                       │                                       │
      │ ───────────────────────────────────────►│ name = recv()                         │
      │                                         │ print "('127.0.0.1', 51234) joined as Alice"   handout 5.1
      │  "Connected users: Bob, Carol\n"        │                                       │
      │ ◄───────────────────────────────────────│ (or "You are the first one here")     handout 5.2 → criterion 7
      │                                         │ "Alice joined the chat\n" ───────────►│ handout 5.3
      │  sendall("hi!")                         │                                       │
      │ ───────────────────────────────────────►│ recv() → "hi!"                        │
      │                                         │ "Alice: hi!\n" ──────────────────────►│ criterion 6 (not back to Alice)
      │  CTRL+C → close()                       │                                       │
      │ ───────────────────────────────────────►│ recv() == b''                         │
      │                                         │ print "Alice left"                    │ handout 6.1
      │                                         │ remove + close(Alice's socket)        │ handout 6.2
      │                                         │ "Alice left the chat\n" ─────────────►│ handout 6.3
```

### 4.8 The client must do two things at once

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
                ...                             # server is gone (see §4.11)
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

### 4.9 Signals in a program with threads

Rules that matter here:

1. **Python always runs signal handlers in the main thread**, whichever thread was running when the signal came.
2. **A main thread blocked in `accept()`, `input()`, `sleep()` or `signal.pause()` is interrupted.** The handler runs, then the blocking call carries on, unless the handler raised or called `sys.exit()`. In a test, `SIGALRM` fired twice while the server sat in `accept()`, and `accept()` still worked afterwards.
3. **`signal.alarm(n)` is one-shot.** Re-arm it inside the handler, as in [`ClassCodes/example_2.py`](../ClassCodes/example_2.py).
4. **A handler must never wait for something the main thread is holding.** The handler runs *inside* the main thread. If the main thread was holding `history_sem` when the signal arrived, a handler calling `history_sem.acquire()` deadlocks.
   * Keep the main thread out of critical regions: it should only `accept()` and start threads.
   * In the `CTRL+C` handler, `acquire(timeout=1)` guards against the rare case of `SIGINT` arriving while the backup handler holds the semaphore.
   * The same goes for a Lab 1-style `print_sem`. This was tested and does freeze the program ([§6.3](#63-one-new-risk-print_sem-inside-signal-handlers)).
5. **`SIGALRM`, `signal.alarm`, `signal.pause` and `SIGKILL` don't exist on Windows.** Run the lab in Docker ([§7](#7-running-on-windows-docker-several-terminals)).

### 4.10 Backing up the conversation every 30 s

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

### 4.11 CTRL+C: closing everything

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

### 4.12 Error-handling cheat sheet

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

### 4.13 Common pitfalls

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

## 5. Practice exercises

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

## 6. From Lab 1 to Lab 2: reuse your design

Lab 1 (`LAB_1/.../ticket_store.py`) scored 100/100, and the feedback singled out the semaphore that makes printing thread-safe. Its structure carries straight over:

* **one object owns** the shared state and the semaphores;
* **every thread gets a reference** to that object;
* **every shared access and every print** sits between `acquire()` and `release()`.

### 6.1 What maps to what

| Lab 1 (`ticket_store.py`) | Lab 2 (`server.py`) |
| :--- | :--- |
| `Store` owns the shared state and all the semaphores | `Server` owns the listening socket, `clients`, `history` and their semaphores |
| `CustomerThread(customer, store)` keeps a reference to the store | `ClientThread(c_socket, address, server)` keeps a reference to the server |
| `super().__init__(name=customer['name'])` | The name is only known after the first `recv()`, so set `self.name = client_name` inside `run()`. This is allowed (tested). |
| `earnings_sem` around `total_earnings` | `clients_sem` around `clients` (register, unregister, broadcast); `history_sem` around `history` (new messages, backup) |
| `print_sem` around every `print` | The same, for every print from any thread. Read the warning in [§6.3](#63-one-new-risk-print_sem-inside-signal-handlers). |
| `store_sem = Semaphore(max_occupancy)`, a counting semaphore | Not needed. `listen(MAX_CONNECTIONS)` only sets the queue of *pending* connections, not the size of the room. |
| `vip_gate_sem`, the turnstile | Not needed |
| `simulate()` starts every thread, then joins them | `run()` loops on `accept()` until `CTRL+C`. Client threads are `daemon=True` and are never joined. |
| `get_elapsed_seconds()` timestamps | `time.strftime('%H:%M:%S')` timestamps in the backup |

Lab 1 had no client, but the same idea works there:

* a small `Client` object owns the socket, a `print_sem` and the `leaving` flag (§4.11);
* the `Receiver` thread gets a reference to it, just as `CustomerThread` got the store.

### 6.2 A skeleton in the Lab 1 style

This is structure only. The method bodies are for you to write; each comment names the exercise that practises it.

```python
class ClientThread(Thread):
    def __init__(self, c_socket, address, server):
        super().__init__(daemon=True)
        self.c_socket = c_socket
        self.address = address
        self.server = server

    def run(self):
        ...
        # 1. first recv() = the client's name -> self.name = ...                   (Ex 7)
        # 2. joined: print it (print_sem); holding clients_sem: send the user
        #    list, tell the others, register                                       (Ex 7)
        # 3. loop on recv(): b'' or OSError -> stop; otherwise add to history
        #    (history_sem) and broadcast "name: text" to the others (clients_sem)   (Ex 8)
        # 4. finally: print "left"; holding clients_sem: unregister and tell the
        #    others; close the socket                                              (Ex 7)


class Server:
    def __init__(self):
        self.s_socket = None
        self.clients = {}                 # name -> socket
        self.clients_sem = Semaphore(1)
        self.history = []                 # messages waiting for the next backup
        self.history_sem = Semaphore(1)
        self.print_sem = Semaphore(1)

    def safe_print(self, text): ...                  # print between print_sem acquire/release
    def broadcast(self, message, exclude=None): ...  # caller holds clients_sem         (Ex 8)
    def backup(self, signum, frame): ...             # SIGALRM handler, re-arms alarm    (Ex 11)
    def shutdown(self, signum, frame): ...           # SIGINT handler                    (Ex 12)

    def run(self):
        signal.signal(signal.SIGINT, self.shutdown)  # a bound method works as a handler (tested)
        signal.signal(signal.SIGALRM, self.backup)
        signal.alarm(BACKUP_INTERVAL)
        ...
        # socket, SO_REUSEADDR, bind (handle OSError), listen                       (Ex 2, 4)
        # while True: accept() -> ClientThread(c_socket, address, self).start()     (Ex 6)
```

```python
class Receiver(Thread):                       # criterion 8                          (Ex 10)
    def __init__(self, client):
        super().__init__(daemon=True)
        self.client = client

    def run(self):
        ...
        # loop on recv(): print at once (print_sem, flush=True)
        # b'' or OSError: if not self.client.leaving -> "Server closed the connection."
        #                 + os.kill(os.getpid(), signal.SIGINT)                       (Ex 12)


class Client:
    def __init__(self, name):
        self.name = name
        self.c_socket = None
        self.print_sem = Semaphore(1)
        self.leaving = False

    def leave(self, signum, frame): ...       # SIGINT handler: leaving = True, shutdown + close, exit (Ex 12)

    def run(self):
        ...
        # connect (ConnectionRefusedError -> message + exit)                         (Ex 4)
        # send the name; recv() and print the user list                              (Ex 10)
        # Receiver(self).start()
        # loop: input() -> sendall() (OSError -> message, then leave)                (Ex 10)
```

### 6.3 One new risk: `print_sem` inside signal handlers

Lab 1 had no signal handlers. Lab 2 has two (`SIGALRM` and `SIGINT`), and Python runs them **inside the main thread**, at whatever point the main thread had reached (§4.9).

**What goes wrong.** Suppose the signal lands while the main thread is holding `print_sem`, in the middle of one of its own prints, and the handler calls `print_sem.acquire()`. The handler waits for a release that can only happen after the handler returns, so the program **freezes for good**. Tested: a plain `acquire()` in a `SIGALRM` handler froze the process, and it was still stuck when it was killed 6 seconds later.

Two habits avoid it:

1. **Keep the main thread's loop free of `print_sem`.** Let the `ClientThread` print the "joined" line; it knows the client's name anyway. The main thread then only calls `accept()` and starts threads.
2. **Inside a handler, never wait forever.** Give every `acquire()` a timeout:

   ```python
   acquired = self.print_sem.acquire(timeout=1)
   print('Shutting down the server...')
   if acquired:
       self.print_sem.release()
   ```

   Tested: with `timeout=1`, the handler printed and the program carried on.

The same rule covers `history_sem` and `clients_sem` inside handlers. For example, `SIGINT` can arrive while the backup handler holds `history_sem`. If the backup handler can't get the semaphore in time, skip this round and re-arm the alarm.

### 6.4 Checklist before submitting

Run these with one server and three clients (§7):

- [ ] Start a client with no server running: descriptive message, no traceback. **(1)**
- [ ] Kill the server abruptly with `kill -9 <pid>` from another terminal, so it can't clean up: every client prints a descriptive message and exits. **(1)**
- [ ] Chat for over 60 s: the backup file holds the conversation in order, with no duplicates. **(2)**
- [ ] `CTRL+C` a client: the server prints "*X* left", the others see "*X* left the chat", no tracebacks. **(3, 5)**
- [ ] `CTRL+C` the server: every client exits by itself, there are no tracebacks, and restarting straight away works. **(3)**
- [ ] Join as the third user:
  - you see the other two names **(7)**
  - they see that you joined **(4)**
  - the server prints your address **(4)**
- [ ] A message from *A* appears **at once** at *B* and *C*, as `A: ...`, and is not echoed back to *A*. **(6, 8)**
- [ ] Send several messages in a row without waiting for anything. **(9)**
- [ ] Send a message with an accent (`é`): no crash.

---

## 7. Running on Windows (Docker, several terminals)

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
