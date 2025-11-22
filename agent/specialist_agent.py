from agno.agent import Agent

from tools.order_tool import get_order_status
from knowledge import knowledge

specialist_agent = Agent(
    name="Specialist Agent",
    description="An agent that can answer questions and handle complex customer complaints",
    role="Handle complex customer complaints and answer questions, use knowledge tools to retrieve relevant policies and order information",
    instructions=[
        "Always search related documents before answering any question",
        "Make deep reasoning before giving the final answer.",
        "Reject customer request that do not meet the policy requirements. Explain the reason why the request is rejected.",
    ],
    model="google:gemini-2.5-flash",
    tools=[get_order_status],
    knowledge=knowledge,
    add_history_to_context=True,
    markdown=True,
)
