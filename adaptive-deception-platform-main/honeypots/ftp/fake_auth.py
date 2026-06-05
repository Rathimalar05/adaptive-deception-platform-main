import uuid

from event_sender import send_event


def handle_login(
    client_ip,
    username,
    password
):

    session_id = str(
        uuid.uuid4()
    )

    print(
        "\n===== FTP LOGIN ====="
    )

    print(
        f"Session: {session_id}"
    )

    print(
        f"IP: {client_ip}"
    )

    print(
        f"User: {username}"
    )

    print(
        f"Pass: {password}"
    )

    print(
        "=====================\n"
    )

    send_event(
        session_id=session_id,
        source_ip=client_ip,
        username=username,
        password=password,
        service="ftp"
    )

    return session_id