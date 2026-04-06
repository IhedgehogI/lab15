from __future__ import annotations

import socket

HOST = "127.0.0.1"
PORT = 9009
UNICODE_SPACE = 65536
DEFAULT_KEY = "ключ"
LINE_ENDING = "\n"


def repeat_key(key: str, size: int) -> str:
    if size <= 0:
        return ""
    if not key:
        raise ValueError("key must not be empty")
    full, tail = divmod(size, len(key))
    return key * full + key[:tail]


def xor_stream(text: str, key: str) -> str:
    expanded_key = repeat_key(key, len(text))
    return "".join(chr((ord(symbol) ^ ord(key_symbol)) % UNICODE_SPACE) for symbol, key_symbol in zip(text, expanded_key))


def encrypt_message(plaintext: str, key: str = DEFAULT_KEY) -> str:
    encrypted = xor_stream(plaintext, key)
    return " ".join(str(ord(symbol)) for symbol in encrypted)


def decrypt_message(payload: str, key: str = DEFAULT_KEY) -> str:
    if not payload.strip():
        return ""
    encrypted = "".join(chr(int(code)) for code in payload.split())
    return xor_stream(encrypted, key)


def send_line(sock: socket.socket, line: str) -> None:
    sock.sendall((line + LINE_ENDING).encode("utf-8"))


def recv_line(sock: socket.socket) -> str:
    chunks: list[bytes] = []
    while True:
        chunk = sock.recv(4096)
        if not chunk:
            break
        chunks.append(chunk)
        if chunk.endswith(LINE_ENDING.encode("utf-8")):
            break
    return b"".join(chunks).decode("utf-8").rstrip(LINE_ENDING)
