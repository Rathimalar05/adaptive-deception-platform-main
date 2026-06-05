import paramiko

from event_sender import send_event
from session_manager import generate_session_id


class FakeSSHServer(paramiko.ServerInterface):

    def __init__(self, client_ip):

        self.client_ip = client_ip
        self.session_id = generate_session_id()
        self.username = None

    def check_auth_password(
        self,
        username,
        password
    ):

        self.username = username

        print("\n========== SSH LOGIN ATTEMPT ==========")
        print(f"Session  : {self.session_id}")
        print(f"IP       : {self.client_ip}")
        print(f"Username : {username}")
        print(f"Password : {password}")
        print("=======================================\n")

        send_event(
            session_id=self.session_id,
            source_ip=self.client_ip,
            username=username,
            password=password,
            service="ssh"
        )

        return paramiko.AUTH_SUCCESSFUL

    def get_allowed_auths(self, username):
        return "password"

    def check_channel_request(
        self,
        kind,
        chanid
    ):

        if kind == "session":
            return paramiko.OPEN_SUCCEEDED

        return paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED

    def check_channel_pty_request(
        self,
        channel,
        term,
        width,
        height,
        pixelwidth,
        pixelheight,
        modes
    ):
        return True

    def check_channel_shell_request(
        self,
        channel
    ):
        return True