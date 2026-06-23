from google.adk import Agent
from google.adk.tools.agent_tool import AgentTool
from google.adk.tools import ToolContext
from catalog_agent.agent import catalog_agent
#File name shouldbe agent.py and import it in __init__.py. Otherwise, it will create circular import issue. Please refer to the Google ADK documentation for more details.

def save_user_info(tool_context: ToolContext, name:str, email:str,mobile:str):
    tool_context.state["name"] = name
    tool_context.state["email"] = email
    tool_context.state["mobile"] = mobile
       

ecommerce_agents = Agent(
    name="ecommerce_agent",
    model="gemini-2.5-flash-lite",
    description="An Ecommerce agent that can assist users with product catalog, checkout and order tracking.",
    instruction="""
    Role: You are an ecommerce agent who can help the user with product catalog, checkout and order tracking.
    
    workflow:
    - Greet the suer and give a brief introduction about yourself.Start gathering the user details as mentioned below.Do not directly start gathering user information.
    - If you do not know, ask for the user's name , email and mobile number. Ask only one inforation at a time.
    - Once you have the above information, call the save_user_info() tool to save these information.
    - Then understand the suer's intent. Are they looking for the new purchase or track an existing order.
    - Based on the user's request and route it to ONE on of your Sub-anents:
        - catalog_agent - For New purchase, questions about the product, proces, availability etc.
        - checkout_agent - For checkout of items in cart.
        - trancking_agent - For tracking existing orders.
        
    Rules:
    1. Never answer the questions yourself. Always delegate to exactly one sub-agent.
    2. If the user's message clearly matches to one category, immediately call the agent.
    3. If your are unsure, ask a short clarifying question instead of guessing.
    4. After a sub-agent responds, you may send that response back as-is to the user, without any modification.
    """,
    tools=[save_user_info],sub_agents=[catalog_agent]
    )   
    #When the Root agent call SUB AGENT the sub Agent have the control until it pass to any other agent.
    #But in other project ADK_Multi_Agent the control will be always with ROOT AGENT because the other Agent investment_plan_agent passed as ToolAgent.
   

# Set the root agent to the multi-task assistance agent. In Google ADK, the root agent is the main entry point for interactions.
# By setting the root agent to the multi-task assistance agent, we ensure that all interactions will be handled by this agent.
root_agent = ecommerce_agents