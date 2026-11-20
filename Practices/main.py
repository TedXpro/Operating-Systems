# import os
# import signal
# import sys
# import time

# from threading import Thread


"""Write Code — Chain Hierarchy (Parent -> Child -> Grandchild): Write a Python script using os.fork() and os.waitpid() that creates a 3-level chain: a Parent creates a Child, and that Child creates a Grandchild. Each process must wait for its own child before printing "<Role> finished", so the guaranteed output order is: Grandchild finished → Child finished → Parent finished."""

# if __name__ == '__main__':
#     child_id = os.fork()

#     if child_id > 0: # parent

#         os.waitpid(child_id, 0)
#         print("Parent finished!")
#     else: # child
#         grand_child_id = os.fork()
#         if grand_child_id > 0: # inside child parent
#             os.waitpid(grand_child_id, 0)
#             print("Child finished")
#         else:
#             print("Grandchild finished")

"""Write Code — Sibling Hierarchy (Child 1 <-- Parent --> Child 2): Write a Python script using os.fork() and os.waitpid() where one Parent creates two sibling Children (make sure Child 1 does not create a child!). Child 1 prints "Child 1", Child 2 prints "Child 2", and the Parent waits for both children to finish before printing "Parent done"."""

# if __name__ == '__main__':
#     child1 = os.fork()
#     if child1 > 0:
#         os.waitpid(child1, 0)

#         child2 = os.fork()
#         if child2 > 0:
#             os.waitpid(child2, 0)
#             print("Parent done")
#         else:
#             print("Child 2")
#     else:
#         print("Child 1")


"""Write Code — Counting & Waiting: Write a Python script where a Parent forks 3 children in a loop, collects their PIDs in a list, and waits for all 3 children to terminate before printing "All 3 finished". (Hint: make sure children break/exit the loop so they don't keep forking more children!)"""

# if __name__ == '__main__':
#     processes = []
#     for i in range(3):
#         child = os.fork()
        
#         if child > 0:
#             processes.append(child)
#             os.waitpid(child, 0)
#         else:
#             print("Chilren running!")
#             time.sleep(1)
#             sys.exit(0)
    
#     print("All 3 finished")


"""Write Code — Override SIGINT + Self-Terminate: Write a Python script from memory that prints its own PID, registers a custom handler for SIGINT, and loops infinitely (while True: pass). When the user presses CTRL+C, the handler must print "Caught SIGINT" (using signal.Signals(signum).name) and then immediately force-terminate the process using the uncatchable signal."""

# def terminate_handle(signum, frame):
#     print("Caught ", signal.Signals(signum).name)

#     os.kill(os.getpid(), signal.SIGKILL)

# if __name__ == '__main__':
#     signal.signal(signal.SIGINT, terminate_handle)

#     print("Process ID: ", os.getpid())

#     while True:
#         pass


"""Write Code — Repeating Alarm (SIGALRM): Write a Python script that triggers a SIGALRM handler every 3 seconds forever, printing "Tick" each time."""

# def alarm_handler(signum, frame):
#     signal.alarm(3)
#     print("Tick")

# if __name__ == "__main__":
#     signal.signal(signal.SIGALRM, alarm_handler)

#     signal.alarm(3)

#     while True:
#         pass


"""Write Code — Countdown + Self-SIGTERM: Write a Python script that registers a custom handler for SIGTERM that prints "Graceful shutdown" and exits cleanly (exit(0)), and then sends SIGTERM to itself using os.kill and os.getpid()."""

# def graceful_handler(signum, frame):
#     print("Graceful shutdown")
#     sys.exit(0)

# if __name__ == "__main__":
#     signal.signal(signal.SIGTERM, graceful_handler)

#     for i in range(5, 0, -1):
#         print(f"Countdown in {i}")
#         time.sleep(1)

#     os.kill(os.getpid(), signal.SIGTERM)


"""Six scanners digitise the 120 books of a library archive at the same time."""
 
from threading import Semaphore, Thread
 
SCANNERS = 6
BOOKS = 120
books_left = BOOKS
books_scanned = 0
shelf_semaphore = Semaphore(value=1)
 
class Scanner(Thread):
    def run(self):
        global books_left, books_scanned
        scanned = 0
 
        while True:
            shelf_semaphore.acquire()
            left = books_left
            books_left = left - 1
            books_scanned += 1
            scanned += 1
            shelf_semaphore.release() 
    
            if books_left == 0:
                print(f"{self.name} scanned {scanned} books")
                return
 
if __name__ == "__main__":
    scanners = []
 
    for i in range(1, SCANNERS + 1):
        scanner = Scanner(name=f"Scanner {i}")
        scanner.start()
        scanners.append(scanner)
 
    for scanner in scanners:
        scanner.join()
 
    print(f"Total: {books_scanned} books scanned out of {BOOKS}, {books_left} left")


