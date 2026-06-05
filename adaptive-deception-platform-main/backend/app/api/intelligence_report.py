from fastapi import APIRouter

from app.database.database import SessionLocal

from app.models.command_event import (
    CommandEvent
)

from app.services.persona_engine import (
    determine_persona
)

from app.services.ioc_engine import (
    extract_iocs
)

router = APIRouter()


@router.get(
    "/intelligence-report/{session_id}"
)
def intelligence_report(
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

    command_text = [
        c.command
        for c in commands
    ]

    persona = determine_persona(
        command_text
    )

    iocs = extract_iocs(
        commands
    )

    return {

        "session_id": session_id,

        "persona": persona,

        "iocs": iocs
    }