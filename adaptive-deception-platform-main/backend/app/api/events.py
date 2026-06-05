from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.attack_event import AttackEvent
from app.models.schemas import AttackEventCreate

router = APIRouter()


@router.post("/events")
def create_event(event: AttackEventCreate):

    db: Session = SessionLocal()

    attack = AttackEvent(
    session_id=event.session_id,
    source_ip=event.source_ip,
    username=event.username,
    password=event.password,
    service=event.service
    )

    db.add(attack)
    db.commit()
    db.refresh(attack)

    db.close()

    return {
        "message": "Attack event stored",
        "id": attack.id
    }


@router.get("/events")
def get_events():

    db: Session = SessionLocal()

    events = db.query(AttackEvent).all()

    db.close()

    return events