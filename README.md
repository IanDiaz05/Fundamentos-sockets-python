# Implementación de Comunicación Bidireccional con Sockets (TCP/UDP)

Este proyecto proporciona una implementación robusta y modular de comunicación entre procesos utilizando la API de Sockets de Berkeley en Python. El sistema permite el intercambio de mensajes bidireccionales utilizando tanto el protocolo **TCP** (orientado a la conexión) como el protocolo **UDP** (no orientado a la conexión).

## Características Técnicas

* **Arquitectura modular:** Implementación basada en clases para separar la lógica del servidor y el cliente.
* **Dualidad de Protocolos:** Soporte para TCP y UDP seleccionable mediante argumentos de línea de comandos.
* **Gestión de Logs:** Uso del módulo `logging` de Python para un rastreo detallado de eventos y errores en tiempo real.
* **Robustez:** Manejo de excepciones para conexiones rechazadas, tiempos de espera (timeouts) en UDP y cierres limpios de terminal (`KeyboardInterrupt`).

## Estructura del Proyecto

```text
.
├── server.py    # Clase Servidor (TCP/UDP) y lógica de escucha.
├── client.py     # Clase Cliente (TCP/UDP) y lógica de envío.
└── README.md      # Documentación técnica del proyecto.
```

## Requisitos

* Python 3.8 o superior.
* No se requieren dependencias externas (solo librerías estándar).

## Instrucciones de Uso

### 1. Pruebas con TCP

TCP garantiza que los datos lleguen íntegros y en orden. Se requiere que el servidor esté activo antes de que el cliente intente la conexión.

**Iniciar Servidor:**
```sh
python3 server.py --protocolo tcp
```

**Ejecutar Cliente:**
```sh
python3 client.py --protocolo tcp --mensaje "Hola Mundo desde TCP"
```

### 2. Pruebas con UDP

UDP es más rápido pero no garantiza la entrega. El cliente envía los datos directamente a la dirección IP y puerto sin un saludo previo.

**Iniciar Servidor:**
```sh
python server.py --protocolo udp
```

**Ejecutar Cliente:**
```sh
python client.py --protocolo udp --mensaje "Mensaje rápido vía UDP"
```

## Detalles de Implementación

### Flujo de Sockets TCP
1.  **Servidor:** `socket()` -> `bind()` -> `listen()` -> `accept()`. El servidor se bloquea en `accept` hasta recibir un *Three-way handshake*.
2.  **Cliente:** `socket()` -> `connect()`. Establece el enlace antes de transmitir.
3.  **Transmisión:** Se utiliza `sendall()` y `recv()` para asegurar la integridad del flujo de bytes.

### Flujo de Sockets UDP
1.  **Servidor:** `socket()` -> `bind()` -> `recvfrom()`. No hay escucha activa (`listen`), solo recepción de datagramas.
2.  **Cliente:** `socket()` -> `sendto()`. Envía el datagrama directamente a la dirección destino.
3.  **Timeout:** El cliente implementa un `settimeout(2.0)` para evitar quedar bloqueado si el datagrama de respuesta del servidor se pierde.

## Captura de Evidencias

Para la entrega académica, se recomienda adjuntar capturas de pantalla de la terminal mostrando:
1.  La inicialización del servidor con el log de "escuchando".
2.  La ejecución del cliente y la recepción del mensaje en el servidor.
3.  La respuesta del servidor mostrada en la terminal del cliente.

---
**Autores:**
- Ian Diaz | 230301007
- Miguel Borges | 230300745

**Proyecto:** Fundamentos de Sockets en Python