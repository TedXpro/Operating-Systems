"""
This example demonstrates how to start and join multiple threads
"""

from threading import Thread


class MyThread(Thread):
    def run(self):
        """
        Method representing the thread’s activity.
        :return: None
        """

        pass


if __name__ == '__main__':
    threads = []

    for _ in range(10):
        t = MyThread()
        t.start()

        # If we join the thread here, the others won't be created until the last finishes executing
        # To solve this, we add the thread to a list, and we'll join it later
        threads.append(t)

    # After all the threads have been started, wait for their execution
    for t in threads:
        t.join()
