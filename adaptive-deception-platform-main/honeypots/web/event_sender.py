import requests

from config import API_ENDPOINT


def send_event(
    session_id,
    source_ip,
    username,
    password,
    service="web"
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