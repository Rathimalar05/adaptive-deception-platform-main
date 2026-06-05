import socket
import threading

import paramiko

from config import HOST_KEY_PATH, SSH_PORT
from fake_auth import FakeSSHServer
from fake_shell import execute_command

from event_sender import (
    send_command,
    get_profile
)


host_key = paramiko.RSAKey(
    filename=HOST_KEY_PATH
)


def handle_client(
    client_socket,
    address
):

    print(
        f"[+] Connection from {address[0]}"
    )

    transport = paramiko.Transport(
        client_socket
    )

    transport.add_server_key(
        host_key
    )

    server = FakeSSHServer(
        address[0]
    )

    try:

        transport.start_server(
            server=server
        )

        channel = transport.accept(
            20
        )

        if channel is None:

            print(
                "[!] No channel established"
            )

            return

        channel.send(
            "\r\nWelcome to Corporate Linux Server\r\n\r\n"
        )

        while True:

            prompt = (
                f"{server.username}@corp-server:~$ "
            )

            channel.send(prompt)

            command = ""

            while True:

                data = channel.recv(1)

                if not data:
                    return

                char = data.decode(
                    errors="ignore"
                )

                # Enter
                if char in (
                    "\r",
                    "\n"
                ):

                    channel.send(
                        "\r\n"
                    )

                    break

                # Backspace
                if char in (
                    "\x08",
                    "\x7f"
                ):

                    if len(command) > 0:

                        command = command[:-1]

                        channel.send(
                            "\b \b"
                        )

                    continue

                command += char

                channel.send(char)

            command = command.strip()

            if not command:
                continue

            print(
                f"[+] Command: {command}"
            )

            profile = get_profile(
                server.session_id
            )

            print(
                f"[+] Profile: {profile}"
            )

            response = execute_command(
                command,
                profile
            )

            send_command(
                session_id=server.session_id,
                command=command,
                response=response
            )

            channel.send(
                response + "\r\n"
            )

            if command == "exit":

                channel.send(
                    "logout\r\n"
                )

                channel.close()

                break

    except Exception as e:

        print(
            f"[!] Error: {e}"
        )

    finally:

        transport.close()


def start_server():

    server_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server_socket.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server_socket.bind(
        (
            "0.0.0.0",
            SSH_PORT
        )
    )

    server_socket.listen(
        100
    )

    print(
        f"[+] SSH Honeypot Listening on Port {SSH_PORT}"
    )

    while True:

        client_socket, address = (
            server_socket.accept()
        )

        client_thread = threading.Thread(
            target=handle_client,
            args=(
                client_socket,
                address
            )
        )

        client_thread.daemon = True

        client_thread.start()


if __name__ == "__main__":

    start_server()