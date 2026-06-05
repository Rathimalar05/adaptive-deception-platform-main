import requests

from config import API_ENDPOINT


def send_event(
    session_id,
    source_ip,
    username,
    password,
    service="ftp"
):

    payload = {

        "session_id": session_id,

        "source_ip": source_ip,

        "username": username,

        "password": password,

        "service": service
    }

    try:

        requests.post(
            API_ENDPOINT,
            json=payload,
            timeout=5
        )

    except Exception as e:

        print(
            f"[!] API Error: {e}"
        )

def send_command(
    session_id,
    command,
    response
):

    payload = {
        "session_id": session_id,
        "command": command,
        "response": response
    }

    try:

        response = requests.post(
            "http://127.0.0.1:8000/commands",
            json=payload,
            timeout=5
        )

        print(
            f"[+] Command stored: {response.status_code}"
        )

    except Exception as e:

        print(
            f"[!] Command API Error: {e}"
        )

