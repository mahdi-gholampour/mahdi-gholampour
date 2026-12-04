"""Educational read-only Modbus/TCP FC04 subset, bound to loopback."""
from contextlib import contextmanager
import socket
import socketserver
import struct
from threading import Thread

REGISTER_COUNT = 9
UNIT = 1
FUNCTION = 4


class ProtocolError(ValueError):
    pass


def recv_exact(sock, count):
    data = bytearray()
    while len(data) < count:
        chunk = sock.recv(count - len(data))
        if not chunk:
            raise ProtocolError("Truncated TCP frame")
        data.extend(chunk)
    return bytes(data)


def frame(transaction, unit, pdu):
    return struct.pack(">HHHB", transaction, 0, len(pdu) + 1, unit) + pdu


def receive(sock):
    transaction, protocol, length, unit = struct.unpack(">HHHB", recv_exact(sock, 7))
    if protocol != 0 or not 2 <= length <= 254:
        raise ProtocolError("Invalid MBAP header")
    return transaction, unit, recv_exact(sock, length - 1)


def decode_response(transaction, actual_transaction, unit, pdu):
    if actual_transaction != transaction or unit != UNIT:
        raise ProtocolError("Response identity mismatch")
    if len(pdu) == 2 and pdu[0] == (FUNCTION | 0x80):
        raise ProtocolError(f"Device exception {pdu[1]}")
    if len(pdu) != 2 + 2 * REGISTER_COUNT or pdu[:2] != bytes([FUNCTION, 2 * REGISTER_COUNT]):
        raise ProtocolError("Unexpected register payload")
    return struct.unpack(">" + "H" * REGISTER_COUNT, pdu[2:])


def reply(pdu, registers):
    if pdu[0] != FUNCTION:
        return bytes([pdu[0] | 0x80, 1])
    if len(pdu) != 5:
        return bytes([FUNCTION | 0x80, 3])
    start, count = struct.unpack(">HH", pdu[1:])
    if not 1 <= count <= 125:
        return bytes([FUNCTION | 0x80, 3])
    if start + count > len(registers):
        return bytes([FUNCTION | 0x80, 2])
    return bytes([FUNCTION, count * 2]) + struct.pack(">" + "H" * count, *registers[start:start + count])


class Handler(socketserver.BaseRequestHandler):
    def handle(self):
        self.request.settimeout(2)
        try:
            transaction, unit, pdu = receive(self.request)
            if unit != UNIT:
                raise ProtocolError("Wrong simulated unit")
            registers = self.server.registers
            self.request.sendall(frame(transaction, unit, reply(pdu, registers)))
        except (OSError, ProtocolError):
            return


@contextmanager
def simulator(initial_registers):
    with socketserver.TCPServer(("127.0.0.1", 0), Handler) as server:
        server.registers = tuple(initial_registers)
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": .05}, daemon=True)
        thread.start()
        try:
            yield server
        finally:
            server.shutdown()
            thread.join(timeout=3)


def read_snapshot(port, transaction):
    # No externally configurable host, write operation or discovery.
    with socket.create_connection(("127.0.0.1", port), timeout=2) as sock:
        sock.sendall(frame(transaction, UNIT, struct.pack(">BHH", FUNCTION, 0, REGISTER_COUNT)))
        actual, unit, pdu = receive(sock)
        return decode_response(transaction, actual, unit, pdu)
