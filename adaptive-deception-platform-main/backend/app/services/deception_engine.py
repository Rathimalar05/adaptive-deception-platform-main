def determine_interest(commands):

    command_text = " ".join(commands).lower()

    finance_keywords = [
        "finance",
        "salary",
        "payroll",
        "budget"
    ]

    network_keywords = [
        "ifconfig",
        "netstat",
        "ip",
        "network"
    ]

    credential_keywords = [
        "passwd",
        "shadow",
        "sudo",
        "su"
    ]

    if any(
        keyword in command_text
        for keyword in finance_keywords
    ):
        return "finance"

    if any(
        keyword in command_text
        for keyword in network_keywords
    ):
        return "network"

    if any(
        keyword in command_text
        for keyword in credential_keywords
    ):
        return "credentials"

    return "generic"

def generate_ls_output(profile):

    decoys = {

        "finance":
        [
            "finance.xlsx",
            "salary_2025.xlsx",
            "executive_payroll.xlsx",
            "budget_forecast.pdf"
        ],

        "network":
        [
            "router_config.txt",
            "vpn_credentials.txt",
            "network_map.vsdx",
            "firewall_backup.cfg"
        ],

        "credentials":
        [
            "passwd_backup",
            "user_accounts.csv",
            "service_credentials.txt",
            "shadow_copy"
        ],

        "generic":
        [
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