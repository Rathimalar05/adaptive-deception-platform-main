RISK_SCORES = {

    "Discovery": 1,

    "Reconnaissance": 2,

    "Collection": 5,

    "Credential Access": 10,

    "Privilege Escalation": 15,

    "Unknown": 0
}


def calculate_score(tactic: str):

    return RISK_SCORES.get(
        tactic,
        0
    )


def threat_level(score: int):

    if score >= 20:
        return "High"

    if score >= 10:
        return "Medium"

    return "Low"