"""
This example demonstrates how to create a parent-child process hierarchy (forking)
"""

import os


if __name__ == '__main__':
    var_a = 0

    print('Parent pid is', os.getpid(), end='\n\n')

    # Create a child process and get its id
    child_pid = os.fork()

    # Inside this branch, we are in the parent
    if child_pid > 0:
        var_b = 1

        # Wait for the child to complete its execution
        os.waitpid(child_pid, 0)
    # Inside this branch, we are in the child
    else:
        var_c = 1

    # All this code below will be executed in BOTH processes
    try:
        print(f'({os.getpid()}) var_a is', var_a)
    except NameError:
        print(f'({os.getpid()}) var_a is not defined')

    try:
        print(f'({os.getpid()}) var_b is', var_b)
    except NameError:
        print(f'({os.getpid()}) var_b is not defined')

    try:
        print(f'({os.getpid()}) var_c is', var_c)
    except NameError:
        print(f'({os.getpid()}) var_c is not defined')
