"""
This example demonstrates how to start a thread and join it (wait until it finishes executing)
"""

import time

from threading import Thread


class MyThread(Thread):
    def __init__(self, name, sleep_time):
        super().__init__(name=name)
        self.sleep_time = sleep_time

    def run(self):
        """
        Method representing the thread’s activity.
        :return: None
        """

        print(f'\t[{self.name}] Sleeping {self.sleep_time} seconds.')
        time.sleep(self.sleep_time)
        print(f'\t[{self.name}] Done sleeping.')


if __name__ == '__main__':
    # Instantiate threads using the Thread base class
    t1 = MyThread(name='Thread 1', sleep_time=3)
    t2 = MyThread(name='Thread 2', sleep_time=7)

    print('Executed before the thread ends')

    # Start the threads (executes the run method)
    t1.start()
    t1.join()

    # Pause process until thread executes
    t2.start()
    t2.join()

    print('Executed after the thread ends')
