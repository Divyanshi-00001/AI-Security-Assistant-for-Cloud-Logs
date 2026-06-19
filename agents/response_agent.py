from crewai import Agent


response_agent = Agent(

    role="Incident Responder",

    goal="""
    Recommend remediation steps.
    """,

    backstory="""
    Expert in cyber defense
    and incident response.
    """,

    verbose=True
)