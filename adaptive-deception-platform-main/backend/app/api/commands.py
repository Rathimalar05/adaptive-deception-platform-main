from fastapi import APIRouter
from app.database.database import SessionLocal
from app.models.command_event import CommandEvent
from app.models.command_schema import CommandEventCreate
from app.services.mitre_mapper import map_command
from app.services.profiler import classify_command
from app.services.risk_engine import calculate_score
from app.services.risk_engine import threat_level
router = APIRouter()


@router.post("/commands")
def create_command(command: CommandEventCreate):

    db = SessionLocal()
    mitre_id, mitre_name = map_command(
        command.command
    )

    tactic = classify_command(
        command.command
    )

    score = calculate_score(
        tactic
    )

    level = threat_level(
        score
    )

    event = CommandEvent(
        session_id=command.session_id,
        command=command.command,
        response=command.response,
        tactic=tactic,
        mitre_id=mitre_id,
        mitre_name=mitre_name,
        risk_score=score,
        threat_level=level
    )
    db.add(event)

    db.commit()

    db.refresh(event)

    db.close()

    return {
        "message": "Command stored",
        "id": event.id
    }


@router.get("/commands")
def get_commands():

    db = SessionLocal()

    commands = (
        db.query(CommandEvent)
        .order_by(CommandEvent.id.desc())
        .all()
    )

    db.close()

    return commands