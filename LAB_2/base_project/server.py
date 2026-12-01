import socket
from threading import Thread, Semaphore
import signal
import os

PORT = 5432
ADDRESS = ''
MAX_CONNECTIONS = 4

class ClientThread(Thread):
    def __init__(self, c_socket, address):
        self.c_socket = c_socket
        self.address = address

    def run(self):
        print(f'Client on address {self.address} connected')
            
        msg = self.c_socket.recv(1024)

        if msg == b'':
            # Error
            pass
        else:
            msg = msg.decode('ascii')
            print(f'Client on address {self.address} sent: {msg}')

            self.c_socket.send('Bye client'.encode('ascii'))
            self.c_socket.close()

class Server:
    def __init__(self):
        pass

    def run_server():
        s_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s_socket.bind((ADDRESS, PORT))
        s_socket.listen(MAX_CONNECTIONS)
    
        print('Started server on', socket.gethostname(), 'and port', PORT)
    
        while True:
            c_socket, address = s_socket.accept()

            thread = ClientThread(c_socket, address)
            thread.start()

def interupt_handler(signum, frame):
    print("Thank you for using the Server")

    os.kill(os.getpid(), signal.SIGKILL)

def alarm_handler(signum, frame):
    # dump the entire current memory to the end of the file! protected with the semaphore

if __name__ == '__main__':
    signal.signal(signal.SIGINT, interupt_handler)
    signal.signal(signal.SIGALRM, alarm_handler)

    signal.alarm(30)

    server = Server()
    server.run_server()
    