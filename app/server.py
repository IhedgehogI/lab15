from __future__ import annotations

import socket

from crypto_adapter import HOST, PORT, decrypt_message, encrypt_message, recv_line, send_line


def build_reply(message: str) -> str:
    return f"ОТВЕТ: {message}"


def run_server() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(1)
        print(f"Сервер слушает {HOST}:{PORT}")

        connection, address = server.accept()
        with connection:
            print(f"Подключение от {address[0]}:{address[1]}")
            payload = recv_line(connection)
            message = decrypt_message(payload)
            print("Получено после расшифровки:", message)

            response = build_reply(message)
            send_line(connection, encrypt_message(response))
            print("Ответ отправлен")


if __name__ == "__main__":
    run_server()
