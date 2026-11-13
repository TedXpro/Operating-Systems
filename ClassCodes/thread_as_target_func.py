"""
This example demonstrates how to start a thread and join it (wait until it finishes executing)
"""

import time

from threading import Thread


def thread_func(sleep_time, thread_name):
    """
    Method representing the thread’s activity.
    :return: None
    """

    print(f'\t[{thread_name}] Sleeping {sleep_time} seconds.')
    time.sleep(sleep_time)
    print(f'\t[{thread_name}] Done sleeping.')


if __name__ == '__main__':
    # Instantiate threads using the Thread base class
    t1 = Thread(name='Thread 1', target=thread_func, args=(3, 'Thread 1'))
    t2 = Thread(name='Thread 2', target=thread_func, args=(7, 'Thread 2'))

    print('Executed before the thread ends')

    # Start the threads (executes the run method)
    t1.start()
    t2.start()

    # Pause process until thread executes
    t1.join()
    t2.join()

    print('Executed after the thread ends')
