from pydantic import BaseModel


class CommandEventCreate(BaseModel):

    session_id: str
    command: str
    response: str