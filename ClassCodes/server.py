import socket
from threading import Thread

PORT = 5432
ADDRESS = ''
MAX_CONNECTIONS = 4


def handle_client(c_socket):
    print(f'Client on address {address} connected')

    msg = c_socket.recv(1024)

    if msg == b'':
        # Error
        pass
    else:
        msg = msg.decode('ascii')
        print(f'Client on address {address} sent: {msg}')

        c_socket.send('Bye client'.encode('ascii'))
        c_socket.close()


if __name__ == '__main__':
    s_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s_socket.bind((ADDRESS, PORT))
    s_socket.listen(MAX_CONNECTIONS)

    print('Started server on', socket.gethostname(), 'and port', PORT)

    while True:
        c_socket, address = s_socket.accept()
        Thread(target=handle_client, args=(c_socket,)).start()
