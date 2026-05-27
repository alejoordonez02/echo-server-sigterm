import sys
from signal import SIGINT, SIGTERM, signal
from socket import AF_INET, SHUT_RDWR, SOCK_STREAM, socket

BUFF_SIZE = 1024


class EchoServer:
    def __init__(self, address: tuple[str, int]) -> None:
        self._keep_running = False
        signal(SIGINT, self.stop)
        signal(SIGTERM, self.stop)
        self.skt = socket(AF_INET, SOCK_STREAM)
        self.skt.bind(address)

    def run(self):
        self._keep_running = True
        self.skt.listen()
        while self._keep_running:
            try:
                client, _ = self.skt.accept()
                msg = client.recv(BUFF_SIZE)
                client.send(msg)
            except OSError:
                if not self._keep_running:
                    break

    def stop(self, _signum, _frame):
        print("stopping echo server")
        self._keep_running = False
        self.skt.shutdown(SHUT_RDWR)
        self.skt.close()


def main():
    args = sys.argv
    if len(args) != 3:
        print("usage: args[0] <ip> <port>")
        exit(1)

    address = (args[1], int(args[2]))

    server = EchoServer(address)
    server.run()


if __name__ == "__main__":
    main()
