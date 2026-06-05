MITRE_MAPPINGS = {

    "whoami": (
        "T1033",
        "System Owner/User Discovery"
    ),

    "hostname": (
        "T1082",
        "System Information Discovery"
    ),

    "pwd": (
        "T1083",
        "File and Directory Discovery"
    ),

    "ls": (
        "T1083",
        "File and Directory Discovery"
    ),

    "find": (
        "T1083",
        "File and Directory Discovery"
    ),

    "cat": (
        "T1005",
        "Data From Local System"
    ),
    
    "sudo": (
        "T1548",
        "Abuse Elevation Control Mechanism"
    ),

    "su": (
        "T1548",
        "Abuse Elevation Control Mechanism"
    ),

    "sudo su": (
        "T1548",
        "Abuse Elevation Control Mechanism"
    )
}


def map_command(command: str):

    command = command.lower().strip()

    for keyword, mapping in MITRE_MAPPINGS.items():

        if keyword in command:
            return mapping

    return (
        "UNKNOWN",
        "Unknown Technique"
    )