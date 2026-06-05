import socket
import threading

from config import FTP_PORT

from fake_auth import handle_login

from fake_files import FILES

from event_sender import send_command
def handle_client(
    client_socket,
    address
):

    client_socket.send(
        b"220 FTP Server Ready\r\n"
    )

    username = ""
    password = ""

    session_id = None

    while True:

        data = (
            client_socket.recv(1024)
            .decode()
            .strip()
        )

        if not data:
            break

        print(
            f"[FTP] {data}"
        )

        if data.startswith(
            "USER "
        ):

            username = data[5:]

            client_socket.send(
                b"331 Password required\r\n"
            )

        elif data.startswith(
            "PASS "
        ):

            password = data[5:]

            session_id = handle_login(
                address[0],
                username,
                password
            )

            client_socket.send(
                b"230 Login successful\r\n"
            )

        elif data.upper() == "LIST":

            response = (
                "\r\n".join(FILES)
                + "\r\n"
            )

            send_command(
                session_id=session_id,
                command="LIST",
                response="Listed files"
            )

            response = (
                "\r\n".join(FILES)
                + "\r\n"
            )

            client_socket.send(
                response.encode()
            )

        elif data.upper().startswith("GET "):

            filename = data[4:]

            send_command(
                session_id=session_id,
                command=f"GET {filename}",
                response="File downloaded"
            )
            filename = data[4:]

            client_socket.send(
                f"Downloading {filename}\r\n".encode()
            )

        elif data.upper() == "QUIT":

            client_socket.send(
                b"221 Goodbye\r\n"
            )

            break

        else:

            client_socket.send(
                b"500 Unknown command\r\n"
            )

    client_socket.close()


def start_server():

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.bind(
        (
            "0.0.0.0",
            FTP_PORT
        )
    )

    server.listen(5)

    print(
        f"[+] FTP Honeypot on {FTP_PORT}"
    )

    while True:

        client, address = (
            server.accept()
        )

        threading.Thread(
            target=handle_client,
            args=(client, address)
        ).start()


if __name__ == "__main__":

    start_server()