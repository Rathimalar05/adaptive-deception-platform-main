from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from app.database.database import Base


class AttackEvent(Base):
    __tablename__ = "attack_events"

    id = Column(Integer, primary_key=True, index=True)

    session_id = Column(String, nullable=False)

    source_ip = Column(String, nullable=False)

    username = Column(String, nullable=False)

    password = Column(String, nullable=False)

    service = Column(String, nullable=False)

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )