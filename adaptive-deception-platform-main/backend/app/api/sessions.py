from fastapi import APIRouter

from app.database.database import SessionLocal
from app.models.command_event import CommandEvent

router = APIRouter()


@router.get("/sessions/{session_id}")
def get_session(session_id: str):

    db = SessionLocal()

    commands = (
        db.query(CommandEvent)
        .filter(
            CommandEvent.session_id == session_id
        )
        .all()
    )

    db.close()

    return commands