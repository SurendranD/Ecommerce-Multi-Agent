# We use ADK(Google Agent Developement KIT)
# In this Project We define ROOT AGENT and how to ADD SUB AGENT to ROOT AGENT and Based on User PROMPT which SUB AGENT to be Called.And How the collaberation happen between AGENT, Mean how the data passed from One Agent to Another Agent, So we use SESSION and STATE.

# Work Flow

Below is the updated workflow diagram showing the interaction between the agents:
Ecommerce Agent is ROOT AGENT
```mermaid
flowchart LR
	EcommerceAgent["Ecommerce Agent"] --> CatalogAgent["Catalog Agent"]
	CatalogAgent --> CheckoutAgent["Checkout Agent"]
	CheckoutAgent --> OrderSummaryAgent["Order Summary Agent"]

```

Short flow: Ecommerce Agent receives the user request, Catalog Agent supplies product/catalog data, Checkout Agent handles payment and order creation, and Order Summary Agent returns the final order details.

# To run the code open terminal command -> adk web
# It will start the code execution from ROOT Agent

# Youtube 
# https://www.youtube.com/watch?v=6AvvZXfCj5M&list=PLepUU-VyVVV_9-ZwyZRaSz8qji3o258ad&index=7