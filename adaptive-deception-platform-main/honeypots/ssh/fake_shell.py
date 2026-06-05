def generate_ls_output(profile):

    decoys = {

        "finance": [
            "finance.xlsx",
            "salary_2025.xlsx",
            "executive_payroll.xlsx",
            "budget_forecast.pdf"
        ],

        "credentials": [
            "passwd_backup",
            "shadow_copy",
            "service_credentials.txt",
            "user_accounts.csv"
        ],

        "network": [
            "router_config.txt",
            "vpn_credentials.txt",
            "network_map.vsdx",
            "firewall_backup.cfg"
        ],

        "generic": [
            "employees.csv",
            "contracts",
            "finance.xlsx"
        ]
    }

    return "\n".join(
        decoys.get(
            profile,
            decoys["generic"]
        )
    )


def execute_command(
    command,
    profile="generic"
):

    command = command.strip()

    if command == "ls":
        return generate_ls_output(profile)

    fake_responses = {

        "pwd":
        "/home/root",

        "whoami":
        "root",

        "hostname":
        "corp-server",

        "uname -a":
        "Linux corp-server 5.15.0",

        "cat finance.xlsx":
        "Permission denied",

        "exit":
        "logout"
    }

    return fake_responses.get(
        command,
        f"{command}: command not found"
    )