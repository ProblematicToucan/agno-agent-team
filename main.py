from dotenv import load_dotenv
from agno.os import AgentOS
from agent.logistic_team import logistic_team
from knowledge import knowledge

load_dotenv()

agent_os = AgentOS(teams=[logistic_team], knowledge=[knowledge])
app = agent_os.get_app()
