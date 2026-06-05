from pydantic import BaseModel


class AttackEventCreate(BaseModel):
    session_id: str

    source_ip: str

    username: str

    password: str

    service: str