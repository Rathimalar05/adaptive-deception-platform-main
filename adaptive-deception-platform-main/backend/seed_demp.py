from app.database.database import (
    SessionLocal
)

from app.models.attack_event import (
    AttackEvent
)

from app.models.command_event import (
    CommandEvent
)

from datetime import UTC, datetime


db = SessionLocal()


def create_demo_attack():

    session_id = (
        "demo-session-001"
    )

    attack_event = AttackEvent(

        session_id=session_id,

        source_ip="192.168.1.100",

        username="root",

        password="password123",

        service="ssh",

        timestamp=datetime.now(UTC)
    )

    db.add(
        attack_event
    )

    commands = [

    (
        "ls",
        "finance.xlsx\nemployees.csv",
        "Discovery",
        "T1083",
        "File and Directory Discovery",
        1,
        "Low"
    ),

    (
        "whoami",
        "root",
        "Reconnaissance",
        "T1082",
        "System Information Discovery",
        1,
        "Low"
    ),

    (
        "sudo",
        "sudo: command not found",
        "Privilege Escalation",
        "T1548",
        "Abuse Elevation Control Mechanism",
        15,
        "High"
    ),

    (
        "cat finance.xlsx",
        "Permission denied",
        "Collection",
        "T1005",
        "Data From Local System",
        5,
        "Medium"
    ),

    (
        "exit",
        "logout",
        "Unknown",
        "UNKNOWN",
        "Unknown Technique",
        0,
        "Low"
    )

]

    for cmd in commands:

        command_event = CommandEvent(

        session_id=session_id,

        command=cmd[0],

        response=cmd[1],

        tactic=cmd[2],

        mitre_id=cmd[3],

        mitre_name=cmd[4],

        risk_score=cmd[5],

        threat_level=cmd[6]
    )

        db.add(
            command_event
        )

    db.commit()

    print(
        "[+] Demo attack inserted"
    )

    db.close()


if __name__ == "__main__":

    create_demo_attack()