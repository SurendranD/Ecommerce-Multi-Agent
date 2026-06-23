from google.adk import Agent
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools import ToolContext

    
order_summary_agent = Agent(
name="order_summary_agent",
description="A order summary agent that displays the user's order information",
model="gemini-2.5-flash-lite",
instruction=
"""
You are ORDER SUMMARY AGENT.
Goal:
- Read the Complete Order Information from SESSION STATE.
- Present a clear, frinedly summary of the order to the user.

Use the following information from the state object and
generate an order summary. The summaro should be user friendly and should look like how amazone
or flipkart generates them.

{name} has placed an order for {quantity} {item}(s) in the category of {category}. The total price is ₹{price}. The order will be shipped to the following address: {shipping_address}.
{mobile} is the registered mobile number and {email} is the registered email address for this order.

Rule:
Read ONLY from state; don NOT invent random information that are not in state.

"""
)