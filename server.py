import socket
import logging
import argparse

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class TCPServer:    
    def __init__(self, host: str = '127.0.0.1', port: int = 65432):
        self.host = host
        self.port = port

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((self.host, self.port))
            s.listen()
            logging.info(f"Servidor TCP escuchando en {self.host}:{self.port}")

            try:
                while True:
                    conn, addr = s.accept()
                    self._handle_client(conn, addr)
            except KeyboardInterrupt:
                logging.info("Servidor TCP detenido por el usuario.")

    def _handle_client(self, conn, addr):
        """Maneja la recepción y respuesta de datos de un cliente TCP individual."""
        with conn:
            logging.info(f"Conexión TCP establecida con {addr}")
            data = conn.recv(1024)
            if data:
                mensaje = data.decode('utf-8')
                logging.info(f"Mensaje recibido: {mensaje}")
                respuesta = f"Confirmación TCP: Mensaje '{mensaje}' procesado correctamente.".encode('utf-8')
                conn.sendall(respuesta)


class UDPServer:    
    def __init__(self, host: str = '127.0.0.1', port: int = 65432):
        self.host = host
        self.port = port

    def start(self):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.bind((self.host, self.port))
            logging.info(f"Servidor UDP escuchando en {self.host}:{self.port}")

            try:
                while True:
                    data, addr = s.recvfrom(1024)
                    mensaje = data.decode('utf-8')
                    logging.info(f"Mensaje UDP recibido de {addr}: {mensaje}")
                    respuesta = f"Confirmación UDP: Mensaje '{mensaje}' recibido.".encode('utf-8')
                    s.sendto(respuesta, addr)
            except KeyboardInterrupt:
                logging.info("Servidor UDP detenido por el usuario.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Servidor de Sockets")
    parser.add_argument('--protocolo', choices=['tcp', 'udp'], default='tcp', help="Protocolo de red a utilizar (tcp o udp)")
    args = parser.parse_args()

    if args.protocolo == 'tcp':
        server = TCPServer()
    else:
        server = UDPServer()

    server.start()