def generate_report(
    session_id,
    persona,
    iocs,
    attack_graph
):

    report = f"""
THREAT INTELLIGENCE REPORT

Session ID:
{session_id}

Persona:
{persona['persona']}

Confidence:
{persona['confidence']}%

Risk Level:
{iocs['risk_level']}

Observed Tactics:
{', '.join(iocs['tactics'])}

MITRE Techniques:
{', '.join(iocs['mitre_ids'])}

Attack Path:
{' -> '.join(attack_graph['nodes'])}

Executive Summary:
The attacker was classified as a
{persona['persona']} and demonstrated
behavior consistent with
{', '.join(iocs['tactics'])} activity.

Technical Summary:
Observed commands included:
{', '.join(iocs['commands'])}

Recommendations:
- Review source IP activity
- Investigate credential exposure
- Monitor related systems
- Correlate with SIEM alerts
"""

    return report.strip()