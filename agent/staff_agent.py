from agno.agent import Agent
from tools.order_tool import get_order_status

staff_agent = Agent(
    name="Staff Agent",
    description="Staff agent that handles simple tasks on logistics like data retrieval, tracking, basic inquiries.",
    role="You are a staff agent that handles simple tasks on logistics like data retrieval, tracking, basic inquiries.",
    model="google:gemini-2.0-flash-lite",
    tools=[get_order_status],
    add_history_to_context=True,
    markdown=True,
)
