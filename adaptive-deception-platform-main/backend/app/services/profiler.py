COMMAND_PROFILES = {
    "whoami": "Reconnaissance",
    "hostname": "Discovery",
    "pwd": "Discovery",
    "ls": "Discovery",
    "cat": "Collection",
    "find": "Collection",
    "sudo": "Privilege Escalation",
    "passwd": "Credential Access",
    "shadow": "Credential Access"
}

def classify_command(command: str):
    command = command.lower()

    for keyword, tactic in COMMAND_PROFILES.items():
        if keyword in command:
            return tactic

    return "Unknown"