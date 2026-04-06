from __future__ import annotations

import socket

from crypto_adapter import HOST, PORT, decrypt_message, encrypt_message, recv_line, send_line


def run_client(message: str) -> str:
    with socket.create_connection((HOST, PORT)) as sock:
        send_line(sock, encrypt_message(message))
        reply_payload = recv_line(sock)
    return decrypt_message(reply_payload)


def main() -> None:
    message = input("Введите сообщение: ").strip()
    response = run_client(message)
    print("Ответ сервера:", response)


if __name__ == "__main__":
    main()
