import requests

from config import API_ENDPOINT


def send_event(
    session_id,
    source_ip,
    username,
    password,
    service="ssh"
):

    payload = {
        "session_id": session_id,
        "source_ip": source_ip,
        "username": username,
        "password": password,
        "service": service
    }

    try:

        response = requests.post(
            API_ENDPOINT,
            json=payload,
            timeout=5
        )

        print(
            f"[+] Event stored: {response.status_code}"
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


def get_profile(
    session_id
):

    try:

        response = requests.get(
            f"http://127.0.0.1:8000/intelligence/{session_id}",
            timeout=5
        )

        data = response.json()

        return data.get(
            "profile",
            "generic"
        )

    except Exception as e:

        print(
            f"[!] Profile API Error: {e}"
        )

        return "generic"