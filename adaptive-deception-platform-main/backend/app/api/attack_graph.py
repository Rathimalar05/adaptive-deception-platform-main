from fastapi import APIRouter

from app.database.database import SessionLocal
from app.models.command_event import CommandEvent

from app.services.attack_graph import (
    generate_attack_graph
)

router = APIRouter()


@router.get(
    "/attack-graph/{session_id}"
)
def attack_graph(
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

    graph = generate_attack_graph(
        commands
    )

    return {
        "session_id": session_id,
        "attack_path": graph
    }