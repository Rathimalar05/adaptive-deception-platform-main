from app.database.database import SessionLocal
from app.models.command_event import CommandEvent

from app.services.deception_engine import (
    determine_interest
)


def get_session_profile(
    session_id
):

    db = SessionLocal()

    commands = (
        db.query(CommandEvent)
        .filter(
            CommandEvent.session_id == session_id
        )
        .all()
    )

    db.close()

    command_list = [
        c.command
        for c in commands
    ]

    return determine_interest(
        command_list
    )