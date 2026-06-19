# from openai import OpenAI
# import os
# from dotenv import load_dotenv

# load_dotenv()


# class LLMExplainer:

#     def __init__(self):

#         self.client = OpenAI(
#             api_key=os.getenv("OPENAI_API_KEY")
#         )

#     def explain_alert(self, alert):

#         prompt = f"""
#             You are a cybersecurity SOC analyst.

#             Analyze this security alert:

#             Threat Type: {alert['threat_type']}
#             Severity: {alert['severity']}
#             Risk Score: {alert['risk_score']}
#             IP: {alert['ip']}
#             Description: {alert['description']}

#             Give:
#             1. What happened
#             2. Risk explanation
#             3. Attack type guess
#             4. Recommended action
#             """

#         response = self.client.chat.completions.create(
#             model="gpt-4o-mini",
#             messages=[
#                 {"role": "system", "content": "You are a SOC analyst."},
#                 {"role": "user", "content": prompt}
#             ]
#         )

#         return response.choices[0].message.content

import os

from dotenv import load_dotenv
from openai import OpenAI

from llm.prompt_templates import (
    SOC_ANALYSIS_PROMPT
)

load_dotenv()


class LLMExplainer:

    def __init__(self):

        api_key = os.getenv(
            "OPENAI_API_KEY"
        )

        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY not found."
            )

        self.client = OpenAI(
            api_key=api_key
        )

    def explain_alert(
        self,
        alert
    ):

        prompt = (
            SOC_ANALYSIS_PROMPT
            .format(
                threat_type=alert[
                    "threat_type"
                ],
                severity=alert[
                    "severity"
                ],
                risk_score=alert[
                    "risk_score"
                ],
                ip=alert["ip"],
                description=alert[
                    "description"
                ]
            )
        )

        response = (
            self.client.chat.completions.create(
                model="gpt-4o-mini",

                messages=[
                    {
                        "role": "system",
                        "content":
                        "You are an expert SOC analyst."
                    },

                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.2
            )
        )

        return (
            response
            .choices[0]
            .message.content
        )