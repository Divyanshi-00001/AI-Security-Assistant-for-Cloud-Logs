from crewai import Agent


detection_agent = Agent(

    role="SOC Detection Analyst",

    goal="""
    Identify attack type
    and severity.
    """,

    backstory="""
    Senior SOC analyst with
    expertise in attack detection.
    """,

    verbose=True
)