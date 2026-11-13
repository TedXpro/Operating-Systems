import os
import time

from threading import Thread

class Printer(Thread):
    def run(self):
        while True:
            print('Hello')
            time.sleep(5)


if __name__ == '__main__':
    p = Printer()
    p.start()

    while True:
        name = input('Whats your name?')
