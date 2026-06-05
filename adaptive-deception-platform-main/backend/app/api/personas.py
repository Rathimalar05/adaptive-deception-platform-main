from fastapi import APIRouter

from app.database.database import SessionLocal
from app.models.command_event import CommandEvent

from app.services.persona_engine import (
    determine_persona
)

router = APIRouter()


@router.get(
    "/persona/{session_id}"
)
def get_persona(
    session_id: str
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

    return determine_persona(
        command_list
    )