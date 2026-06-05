from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.database.database import (
    Base,
    engine,
    SessionLocal
)

from app.models.attack_event import (
    AttackEvent
)

from app.models.command_event import (
    CommandEvent
)

from app.api.events import (
    router as events_router
)

from app.api.commands import (
    router as commands_router
)

from app.api.sessions import (
    router as sessions_router
)

from app.api.attack_graph import (
    router as attack_graph_router
)

from app.api.intelligence import (
    router as intelligence_router
)

from app.api.report import (
    router as report_router
)

from app.api.intelligence_report import (
    router as intelligence_report_router
)

from app.api.personas import (
    router as personas_router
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

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Adaptive Deception Platform",
    version="0.1.0"
)

templates = Jinja2Templates(
    directory="templates"
)

# Routers
app.include_router(events_router)
app.include_router(commands_router)
app.include_router(sessions_router)

app.include_router(intelligence_router)
app.include_router(intelligence_report_router)

app.include_router(personas_router)
app.include_router(report_router)

app.include_router(attack_graph_router)


@app.get("/")
def root():

    return {
        "status": "running",
        "project": "Adaptive Deception Platform"
    }


@app.get(
    "/dashboard",
    response_class=HTMLResponse
)
def dashboard(
    request: Request
):

    db = SessionLocal()

    events = (
        db.query(AttackEvent)
        .order_by(
            AttackEvent.id.desc()
        )
        .all()
    )

    total_sessions = (
        db.query(
            AttackEvent.session_id
        )
        .distinct()
        .count()
    )

    total_commands = (
        db.query(CommandEvent)
        .count()
    )

    total_credentials = (
        db.query(AttackEvent)
        .count()
    )

    latest_session = None
    latest_persona = None
    latest_iocs = None
    latest_attack_graph = None

    if events:

        latest_session = (
            events[0].session_id
        )

        commands = (
            db.query(CommandEvent)
            .filter(
                CommandEvent.session_id
                == latest_session
            )
            .all()
        )

        command_text = [
            c.command
            for c in commands
        ]

        latest_persona = (
            determine_persona(
                command_text
            )
        )

        latest_iocs = (
            extract_iocs(
                commands
            )
        )

        latest_attack_graph = (
            generate_attack_graph(
                commands
            )
        )

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={
            "events": events,

            "total_sessions": total_sessions,
            "total_commands": total_commands,
            "total_credentials": total_credentials,

            "latest_session": latest_session,
            "latest_persona": latest_persona,
            "latest_iocs": latest_iocs,
            "latest_attack_graph": latest_attack_graph
        }
    )


@app.get(
    "/session/{session_id}",
    response_class=HTMLResponse
)
def session_replay(
    request: Request,
    session_id: str
):

    db = SessionLocal()

    commands = (
        db.query(CommandEvent)
        .filter(
            CommandEvent.session_id
            == session_id
        )
        .all()
    )

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="session.html",
        context={
            "session_id": session_id,
            "commands": commands
        }
    )