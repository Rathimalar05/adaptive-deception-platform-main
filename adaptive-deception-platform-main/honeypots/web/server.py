from flask import (
    Flask,
    request,
    render_template
)

import uuid

from event_sender import (
    send_event
)

from config import WEB_PORT


app = Flask(__name__)


@app.route(
    "/",
    methods=[
        "GET",
        "POST"
    ]
)
def login():

    if request.method == "POST":

        username = request.form.get(
            "username"
        )

        password = request.form.get(
            "password"
        )

        session_id = str(
            uuid.uuid4()
        )

        print(
            "\n===== WEB LOGIN ====="
        )

        print(
            f"Session: {session_id}"
        )

        print(
            f"IP: {request.remote_addr}"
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
            source_ip=request.remote_addr,
            username=username,
            password=password,
            service="web"
        )

        return """
        <h1>Authentication Failed</h1>
        """

    return render_template(
        "login.html"
    )
@app.route("/admin")
def admin():

    return render_template(
        "admin.html"
    )


@app.route("/hr")
def hr():

    return render_template(
        "hr.html"
    )

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=WEB_PORT,
        debug=True
    )