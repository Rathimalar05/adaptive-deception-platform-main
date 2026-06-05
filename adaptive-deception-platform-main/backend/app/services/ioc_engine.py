def extract_iocs(commands):

    command_list = []
    mitre_ids = set()
    tactics = set()

    highest_risk = 0

    for command in commands:

        command_list.append(
            command.command
        )

        if (
            command.mitre_id
            and command.mitre_id != "UNKNOWN"
        ):
            mitre_ids.add(
                command.mitre_id
            )

        if (
            command.tactic
            and command.tactic != "Unknown"
        ):
            tactics.add(
                command.tactic
            )

        if command.risk_score:

            highest_risk = max(
                highest_risk,
                command.risk_score
            )

    if highest_risk >= 15:

        risk_level = "High"

    elif highest_risk >= 5:

        risk_level = "Medium"

    else:

        risk_level = "Low"

    return {

        "commands": command_list,

        "mitre_ids": sorted(
            list(mitre_ids)
        ),

        "tactics": sorted(
            list(tactics)
        ),

        "risk_level": risk_level
    }