# Operating Systems — Coursework & Labs

Coursework, lecture materials, practice exercises, and lab implementations for **Operating Systems** (*Master in Computer Science and Business Technology — MCSBT, IE University*).

---

## Repository Structure

```text
OperatingSystems/
├── ClassCodes/                 # In-class Python examples (signals, threads, race conditions)
│   ├── example_1.py            # Custom SIGINT handler + SIGKILL termination
│   ├── example_2.py            # Periodic SIGALRM timer using signal.alarm()
│   ├── thread_as_class.py      # Creating threads by subclassing threading.Thread
│   ├── thread_as_target_func.py# Creating threads with target functions
│   ├── joining_multiple_threads.py # Concurrent start loop + separate join loop
│   ├── mutual_exclusion.py     # Race condition demo on a shared counter
│   ├── printer_thread.py       # Background thread running alongside input()
│   ├── server.py               # Session 6 TCP server: accept loop, one thread per client
│   └── client.py               # Session 6 TCP client: connect, sendall, recv
├── Practices/                  # Practice scripts (process hierarchies, os.fork, waitpid, threads)
│   ├── main.py
│   └── lab2_practice.py        # Lab 2 drills: sockets, client threads, SIGALRM backup, CTRL+C clean-up
├── Slides/                     # Lecture slide decks
│   ├── Session1&2.pdf          # Intro to OS, computer architecture, binary, CPU, compilation
│   ├── Session3.pdf            # Programs, processes, threads, states, OS signals
│   ├── Session4.pdf            # CPU sharing, critical regions, mutual exclusion, semaphores
│   ├── Session6.pdf            # Inter-process communication (IPC) and sockets
│   ├── Session7.pdf            # Process scheduling (FCFS, SJF, round robin, ...)
│   └── Session9.pdf            # Memory management (fragmentation, paging, heap and stack)
├── LAB_1/                      # Lab 1: Synchronising Customers
│   └── base_project/base_project/
│       ├── main.py             # Test harness & thread/earnings validator (read-only)
│       ├── ticket_store.py     # Semaphore-based store & customer thread implementation
│       └── tests/              # Baseline + edge-case JSON test scenarios
├── LAB_2/                      # Lab 2: The Socket Chat Room
│   ├── README.md               # Rubric, slides map, concept guide, practice map, Lab 1 → Lab 2 guide, Docker setup
│   └── base_project/           # Starter server.py & client.py
├── run.sh                      # Docker (python:3.12-slim) runner for Linux/POSIX features on Windows
└── .gitignore
```

---

## Prerequisites & Environment

Several course examples and test validations rely on **POSIX / Linux** features that are unavailable or behave differently on native Windows:
* `os.fork()`, `os.waitpid()` (`Practices/main.py`)
* `signal.SIGALRM`, `signal.alarm()` (`ClassCodes/example_2.py`)
* `signal.SIGKILL` (`ClassCodes/example_1.py`, `LAB_1/.../main.py`)

To run everything in a consistent Linux environment on Windows, use **Docker Desktop** with the included [`run.sh`](run.sh) script (from **Git Bash**), or run `docker run` directly from **PowerShell**.

### Using `run.sh` (Git Bash + Docker Desktop)

[`run.sh`](run.sh) mounts the repository into `/workspace` inside a `python:3.12-slim` container using `--init` (so Python runs as PID ≥ 2 and `SIGKILL` behaves normally).

```bash
# Run any Python script from its directory
cd LAB_1/base_project/base_project
bash ../../../run.sh main.py 50 2

# Or open an interactive bash shell inside the container
bash ../../../run.sh
```

### Using Docker Directly (PowerShell)

```powershell
cd d:\Designs\IEUniversity\Programming\OperatingSystems\LAB_1\base_project\base_project
docker run --rm --init -it -v "${PWD}:/workspace" -w /workspace python:3.12-slim python -u main.py 50 2
```

### Native Python (Windows / macOS / Linux)

```bash
cd LAB_1/base_project/base_project
python main.py 50 2
```

---

## Lab 1 — Synchronising Customers

### Problem Overview

Simulate a virtual ticket store where each customer runs as an independent thread:

1. Wait `joinDelay` seconds before attempting to enter.
2. Respect **store capacity**: at most `max_occupancy` customers can be inside simultaneously.
3. Respect **VIP priority**: VIP customers enter first (after their `joinDelay`), and **no non-VIP customer may enter until all VIP customers have left the store**.
4. Remain inside for `timeInStore` seconds, add `ticketCount * ticket_price` to store earnings, and leave.
5. Synchronize using **only `threading.Semaphore`** (no `Lock`, `Condition`, `Event`, `Barrier`, or active waits).

### Synchronization Design (`ticket_store.py`)

`LAB_1/base_project/base_project/ticket_store.py` implements `Store` and `CustomerThread(Thread)` using five semaphores:

| Semaphore | Initial Value | Purpose |
| :--- | :--- | :--- |
| `store_sem` | `max_occupancy` | Bounds concurrent customers inside the store. |
| `earnings_sem` | `1` | Mutual exclusion when updating `total_earnings`. |
| `print_sem` | `1` | Prevents interleaved console output and keeps timestamps ordered. |
| `vips_sem` | `1` | Mutual exclusion when decrementing the remaining VIP count (`self.vips`). |
| `vip_gate_sem` | `1` if `n_vips == 0` else `0` | **Turnstile gate** blocking regular customers until all VIPs have exited. |

#### Key Design Decisions

* **Turnstile pattern for regular customers:** Non-VIP threads call `vip_gate_sem.acquire()` followed immediately by `vip_gate_sem.release()` *before* `store_sem.acquire()`.
  * Waiting *before* `store_sem.acquire()` prevents deadlock when `max_occupancy = 1` and a regular customer arrives before a VIP.
  * Re-releasing immediately passes the wakeup down the chain so all waiting regular customers (and any arriving later) proceed without blocking, and initializing to `1` when `n_vips == 0` handles zero-VIP runs cleanly.
* **VIP exit ordering:** A VIP prints `(leaving)` and calls `store_sem.release()` *before* decrementing `self.vips` under `vips_sem` and opening `vip_gate_sem` when `self.vips == 0`. This guarantees all VIPs have fully exited before any regular customer enters.

### Test Suite (`LAB_1/base_project/base_project/tests/`)

`main.py` automatically runs every `.json` file in `tests/`, checking thread names/counts via `threading.settrace` and validating total earnings:

| Test File | Scenario Covered |
| :--- | :--- |
| `customers.json` | Official baseline (2 VIPs, 2 regulars, staggered arrivals). |
| `vip_concurrency.json` | Triggers `main.py`’s `max_occupancy = 1` override with early regulars and delayed concurrent VIPs (deadlock check). |
| `no_vips.json` | `n_vips == 0` (turnstile starts open). |
| `all_vips.json` | `n_vips == len(customers)` (no regular customers). |
| `simultaneous_vip_exits.json` | 6 VIPs entering/exiting simultaneously with 6 waiting regulars (`vips_sem` + turnstile stress test). |
| `late_regular_and_vip_gap.json` | Empty-store gap between two VIPs + late regular arriving after all VIPs finish. |
| `duplicate_names.json` | Repeated customer names across VIP/regular roles. |
| `zero_values.json` | Zero `ticketCount`, `joinDelay`, and `timeInStore`. |
| `empty_store.json` | Empty customer list (`[]`). |
| `high_concurrency_stress.json` | 20 overlapping customer threads (8 VIPs, 12 regulars). |

#### Running Lab 1 Tests

```bash
cd LAB_1/base_project/base_project

# Official example (ticket_price=50, max_occupancy=2)
bash ../../../run.sh main.py 50 2

# Single-slot concurrency & deadlock check
bash ../../../run.sh main.py 50 1

# High-concurrency simultaneous exits
bash ../../../run.sh main.py 50 6
```

> **Note on decimal ticket prices:** `main.py` compares earnings using exact `!=` (`expected_earnings != earnings`) against a JSON-order `sum(...)`. With non-binary-exact floats such as `50.2`, different valid thread completion orders can occasionally differ in the ~15th decimal place due to IEEE 754 floating-point non-associativity.
