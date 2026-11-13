"""
This example demonstrates the problem of accessing the critical region in a concurrent manner
"""

import time

from threading import Thread


# Shared variable
counter = 0

# Number of threads and increments per thread
NUM_THREADS = 10
INCREMENTS_PER_THREAD = 100_000


def unsafe_increment_count():
    global counter

    for _ in range(INCREMENTS_PER_THREAD):
        temp = counter + 1
        time.sleep(0.0000001)
        counter = temp


# TODO: fix in class
def safe_increment_count():
    global counter

    for _ in range(INCREMENTS_PER_THREAD):
        temp = counter + 1
        time.sleep(0.0000001)
        counter = temp


if __name__ == '__main__':
    threads = []
    target_func = unsafe_increment_count
    # target_func = safe_increment_count

    for i in range(NUM_THREADS):
        t = Thread(name=f'{i}', target=target_func)
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print(counter)
