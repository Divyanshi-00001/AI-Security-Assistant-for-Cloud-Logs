from crewai import (
    Crew,
    Task,
    Process
)

# from agents.detection_agent import (
#     detection_agent
# )

from agents.investigation_agent import (
    investigation_agent
)

from agents.response_agent import (
    response_agent
)

from agents.report_agent import (
    report_agent
)


class SOCCrew:

    def run(
        self,
        alert
    ):

        detect_task = Task(

            description=f"""
            Analyze:

            {alert}

            Determine attack type,
            severity, and confidence.
            """,

            expected_output="""
            Threat analysis.
            """,

            agent=detection_agent
        )

        investigate_task = Task(

            description=f"""
            Investigate:

            {alert}

            Find evidence and impact.
            """,

            expected_output="""
            Investigation findings.
            """,

            agent=investigation_agent,

            context=[
                detect_task
            ]
        )

        response_task = Task(

            description=f"""
            Suggest remediation:

            {alert}
            """,

            expected_output="""
            Response actions.
            """,

            agent=response_agent,

            context=[
                detect_task,
                investigate_task
            ]
        )

        report_task = Task(

            description="""
            Generate final report.
            """,

            expected_output="""
            Executive SOC report.
            """,

            agent=report_agent,

            context=[
                detect_task,
                investigate_task,
                response_task
            ]
        )

        crew = Crew(

            agents=[
                detection_agent,
                investigation_agent,
                response_agent,
                report_agent
            ],

            tasks=[
                detect_task,
                investigate_task,
                response_task,
                report_task
            ],

            process=Process.sequential,

            verbose=True
        )

        result = crew.kickoff()

        return str(result)