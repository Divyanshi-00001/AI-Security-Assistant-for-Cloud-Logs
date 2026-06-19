SOC_ANALYSIS_PROMPT = """
You are a Senior Security Operations Center (SOC) analyst.

Analyze the following alert:

Threat Type: {threat_type}
Severity: {severity}
Risk Score: {risk_score}
IP Address: {ip}
Description: {description}

Provide:

1. Threat explanation
2. Why this alert is important
3. Recommended actions
4. Short incident summary

Be concise and professional.
"""


DETECTION_PROMPT = """
Analyze this alert and determine:

- Attack type
- Severity
- Confidence level

Alert:
{alert}
"""


INVESTIGATION_PROMPT = """
Investigate the following security event:

{alert}

Provide:
- Evidence
- Attack indicators
- Potential impact
"""


RESPONSE_PROMPT = """
You are an incident responder.

Alert:
{alert}

Suggest:
- Immediate actions
- Containment steps
- Long-term mitigation
"""


REPORT_PROMPT = """
Create an executive SOC report from:

{analysis}

The report should include:
- Executive Summary
- Findings
- Recommendations
"""