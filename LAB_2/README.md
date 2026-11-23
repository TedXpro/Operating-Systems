# Lab 2 — The Socket Chat Room

Starter code is located in [`base_project/`](base_project/) (`server.py` and `client.py`).

---

## Grading Rubric

*(90 points shown across 8 criteria)*

### 1. Connection Errors (5 pts)
* **Excellent (5):** Connection errors are handled perfectly by gracefully shutting down the application and showing a descriptive message when sockets break while sending data or clients try to connect to the server when it is not running.
* **Satisfactory (0):** NA
* **Unsatisfactory (2):** Some connection errors are handled.
* **Poor (0):** No connection errors are handled.

### 2. Conversation Backup (10 pts)
* **Excellent (10):** The server backs-up the conversation every 30 seconds.
* **Satisfactory (0):** NA
* **Unsatisfactory (0):** NA
* **Poor (0):** Not implemented / not working

### 3. Graceful Termination on `CTRL+C` (5 pts)
* **Excellent (5):** Server and client close all open connections when terminating the application(s) with the CTRL + C command.
* **Satisfactory (0):** NA
* **Unsatisfactory (2):** Server and client close some open connections when terminating the application(s) with the CTRL + C command.
* **Poor (0):** Server and client do not close open connections when terminating the application(s) with the CTRL + C command.

### 4. Server Section 5 — New Client Connection (15 pts)
*(Section 5 of "Server application": 1. Print client address joined, 2. Send connected user names to new client, 3. Notify connected users that client Y joined)*
* **Excellent (15):** All 3 features described in section 5 of "Server application" work properly
* **Satisfactory (0):** NA
* **Unsatisfactory (6):** 2 of the 3 features described in section 5 of "Server application" work properly
* **Poor (3):** 1 of the 3 features described in section 5 of "Server application" work properly
* **Poor (0):** None of the 3 features described in section 5 of "Server application" work properly

### 5. Server Section 6 — Client Disconnection (15 pts)
*(Section 6 of "Server application": 1. Print client name left, 2. Properly close connection, 3. Notify connected users that client Y left)*
* **Excellent (15):** All 3 features described in section 6 of "Server application" work properly
* **Satisfactory (0):** NA
* **Unsatisfactory (6):** 2 of the 3 features described in section 6 of "Server application" work properly
* **Poor (3):** 1 of the 3 features described in section 6 of "Server application" work properly
* **Poor (0):** None of the 3 features described in section 6 of "Server application" work properly

### 6. Message Broadcasting (15 pts)
* **Excellent (15):** The server broadcasts new user messages to the other connected users
* **Satisfactory (0):** NA
* **Unsatisfactory (6):** The server broadcasts new user messages to the other connected users, but messages are not preceded by sender's name
* **Poor (0):** Not implemented / not working

### 7. Client Join Display (10 pts)
* **Excellent (10):** When joining the room, the client application shows in the console who are the connected people
* **Satisfactory (0):** NA
* **Unsatisfactory (0):** NA
* **Poor (0):** Not implemented / not working

### 8. Instant Message Printing (15 pts)
* **Excellent (15):** When receiving a new message from the server, it is instantly printed in the console
* **Satisfactory (0):** NA
* **Unsatisfactory (6):** Server messages are displayed in the console, but not instantly
* **Poor (0):** Not implemented / not working
