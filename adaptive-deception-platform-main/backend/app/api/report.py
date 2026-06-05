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

from app.services.attack_graph import (
    generate_attack_graph
)

from app.services.report_generator import (
    generate_report
)

router = APIRouter()


@router.get(
    "/report/{session_id}"
)
def report(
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

    persona = determine_persona(
        command_list
    )

    iocs = extract_iocs(
        commands
    )

    attack_graph = generate_attack_graph(
        commands
    )

    report_text = generate_report(
        session_id,
        persona,
        iocs,
        attack_graph
    )

    return {
        "report": report_text
    }