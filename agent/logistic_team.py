from agno.team.team import Team
from agno.db.sqlite import SqliteDb
from agent.staff_agent import staff_agent
from agent.specialist_agent import specialist_agent

logistic_team = Team(
    name="Logistic Team",
    description="The logistic team is responsible for the overall logistic operations of the company.",
    model="google:gemini-2.0-flash-lite",
    members=[staff_agent, specialist_agent],
    instructions=[
        "You are a supervisor of the logistics team. Classify task levels and delegate to the appropriate agent.",
        "Staff agent handles simple tasks (data retrieval, tracking, basic inquiries).",
        "Specialist agent handles complex tasks requiring reasoning (customer complaints, strategic planning, complex analysis).",
    ],
    db=SqliteDb(db_file="agno.db"),
    markdown=True,
    add_history_to_context=True,
    read_team_history=True,
    respond_directly=True,
    determine_input_for_members=False,
)
