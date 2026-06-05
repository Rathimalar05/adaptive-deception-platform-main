from fastapi import APIRouter

from app.services.session_analyzer import (
    get_session_profile
)

router = APIRouter()


@router.get(
    "/intelligence/{session_id}"
)
def intelligence(
    session_id: str
):

    profile = get_session_profile(
        session_id
    )

    return {
        "session_id": session_id,
        "profile": profile
    }