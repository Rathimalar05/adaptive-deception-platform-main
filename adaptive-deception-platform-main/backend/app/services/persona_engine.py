def determine_persona(commands):

    text = " ".join(commands).lower()

    finance_score = 0
    credential_score = 0
    network_score = 0
    recon_score = 0

    finance_keywords = [
        "finance",
        "salary",
        "payroll",
        "budget",
        "employee",
        "contract"
    ]

    credential_keywords = [
        "sudo",
        "su",
        "passwd",
        "shadow",
        "credential"
    ]

    network_keywords = [
        "ifconfig",
        "netstat",
        "ip",
        "route",
        "network",
        "ping"
    ]

    recon_keywords = [
        "ls",
        "pwd",
        "whoami",
        "hostname",
        "uname"
    ]

    for keyword in finance_keywords:
        if keyword in text:
            finance_score += 1

    for keyword in credential_keywords:
        if keyword in text:
            credential_score += 1

    for keyword in network_keywords:
        if keyword in text:
            network_score += 1

    for keyword in recon_keywords:
        if keyword in text:
            recon_score += 1

    scores = {
        "Financial Hunter": finance_score,
        "Credential Hunter": credential_score,
        "Network Explorer": network_score,
        "Recon Operator": recon_score
    }

    highest_score = max(
        scores.values()
    )

    if highest_score == 0:

        return {
            "persona": "Unknown",
            "confidence": 0,
            "scores": scores
        }

    persona = max(
        scores,
        key=scores.get
    )

    confidence = (
        scores[persona] * 20
    )

    confidence = min(
        confidence,
        95
    )

    return {
        "persona": persona,
        "confidence": confidence,
        "scores": scores
    }