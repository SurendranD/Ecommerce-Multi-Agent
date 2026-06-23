from google.adk import Agent
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools import ToolContext
from order_summary_agent.agent import order_summary_agent

def save_shipping_address(tool_context: ToolContext,address: str):
    tool_context.state["shipping_address"] = address
    
checkout_agent = Agent(
name="checkout_agent",
description="A checkout aent that collects user's shipping address",
model="gemini-2.5-flash-lite",
instruction=
"""
You are CHECKOUt AGENT.
Goal:
- Collec the user's shipping address for the items in cart.
- Use the save_shipping_address tool to save the shipping address in state.
- Then check with the user if they want to view their order summar and transfer to 
the order_summary_agent agent
""",
tools=[save_shipping_address],sub_agents=[order_summary_agent]
)