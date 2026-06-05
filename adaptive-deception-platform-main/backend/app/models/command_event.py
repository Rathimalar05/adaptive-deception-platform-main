from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from app.database.database import Base


class CommandEvent(Base):

    __tablename__ = "command_events"

    id = Column(Integer, primary_key=True)

    session_id = Column(String, nullable=False)

    command = Column(String, nullable=False)

    response = Column(String, nullable=False)

    tactic = Column(String, nullable=False)
    mitre_id = Column(String, nullable=False)

    mitre_name = Column(String, nullable=False)
    risk_score = Column(Integer, nullable=False)

    threat_level = Column(String, nullable=False)
    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )