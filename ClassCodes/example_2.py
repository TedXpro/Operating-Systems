"""
This example demonstrates how to work with the SIGALRM signal
"""

import os
import signal


def signal_handler(signum, frame):
    """
    :param signum: signal number that is invoking this handler
    :param frame: stack trace frame that was interrupted by the signal
    :return: None
    """

    signal.alarm(2)
    print('Interrupted by alarm')


if __name__ == '__main__':
    print('Process id is', os.getpid())

    # Set the signal handler
    signal.signal(signal.SIGALRM, signal_handler)

    # Set a timer of 2 seconds
    signal.alarm(2)

    # Wait endlessly
    while True:
        pass
