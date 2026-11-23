import socket
import sys

PORT = 5432
ADDRESS = '127.0.0.1'


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('You must pass the client name as a command line argument.')
    else:
        client_name = sys.argv[1]

    c_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    c_socket.connect((ADDRESS, PORT))

    print('Connected to server on address', ADDRESS)

    try:
        c_socket.sendall(f'Hello, I am {client_name}'.encode('ascii'))
    except socket.error:
        pass
    else:
        response = c_socket.recv(1024)

        if response == b'':
            # Error
            pass
        else:
            print('Server sent:', response.decode('ascii'))
            c_socket.close()
