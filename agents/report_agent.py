from crewai import Agent


report_agent = Agent(

    role="SOC Report Writer",

    goal="""
    Generate executive-level
    security reports.
    """,

    backstory="""
    Converts technical details
    into business reports.
    """,

    verbose=True
)