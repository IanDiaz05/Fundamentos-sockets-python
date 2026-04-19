import socket
import logging
import argparse

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class TCPClient:
    """Cliente TCP que establece conexión antes de enviar datos."""
    
    def __init__(self, host: str = '127.0.0.1', port: int = 65432):
        self.host = host
        self.port = port

    def send_message(self, message: str):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.connect((self.host, self.port))
                s.sendall(message.encode('utf-8'))
                
                data = s.recv(1024)
                logging.info(f"Respuesta del servidor: {data.decode('utf-8')}")
            except ConnectionRefusedError:
                logging.error("Conexión rechazada.")


class UDPClient:
    """Cliente UDP que envía datagramas directamente sin conexión previa."""
    
    def __init__(self, host: str = '127.0.0.1', port: int = 65432):
        self.host = host
        self.port = port

    def send_message(self, message: str):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.sendto(message.encode('utf-8'), (self.host, self.port))
            
            # Se configura un timeout para evitar bloqueos si el paquete se pierde
            s.settimeout(2.0)
            try:
                data, server = s.recvfrom(1024)
                logging.info(f"Respuesta del servidor: {data.decode('utf-8')}")
            except socket.timeout:
                logging.error("Tiempo de espera agotado. El paquete pudo perderse o el servidor no responde.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Cliente de Sockets")
    parser.add_argument('--protocolo', choices=['tcp', 'udp'], default='tcp', help="Protocolo de red a utilizar (tcp o udp)")
    parser.add_argument('--mensaje', type=str, default='Prueba de conectividad', help="Mensaje a enviar al servidor")
    args = parser.parse_args()

    if args.protocolo == 'tcp':
        client = TCPClient()
    else:
        client = UDPClient()

    client.send_message(args.mensaje)