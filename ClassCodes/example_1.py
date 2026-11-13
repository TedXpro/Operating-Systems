"""
This example demonstrates how to define a handler for the SIGINT signal
"""

import os
import signal


def signal_handler(signum, frame):
    """
    :param signum: signal number that is invoking this handler
    :param frame: stack trace frame that was interrupted by the signal
    :return: None
    """

    signame = signal.Signals(signum).name

    print('Received signal', signame)

    # When a process receives a SIGINT signal, it should finish its execution
    # We are overriding that behavior by defining a signal handler
    # To make our process finish either way, we can send ourselves the SIGKILL signal
    os.kill(os.getpid(), signal.SIGKILL)


if __name__ == '__main__':
    print('Process id is', os.getpid())

    # Set the signal handler
    signal.signal(signal.SIGINT, signal_handler)

    # Wait endlessly
    while True:
        pass
