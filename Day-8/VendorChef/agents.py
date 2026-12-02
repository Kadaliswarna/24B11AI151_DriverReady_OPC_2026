import logging

from langchain.agents import create_agent

from tools import llm, find_suppliers, compare_prices

log = logging.getLogger("vendorchef")

SUPPLIER_SEARCH_PROMPT = """
You are the Supplier Search Agent for VendorChef AI.
Your responsibilities:
- Find suppliers for restaurant ingredients.
- Use find_suppliers when the user gives an item, quantity and unit.
- Use compare_prices when the user asks to compare ingredient prices.
- Report supplier ID, supplier name, unit price, MOQ, delivery days,
  quality score and reliability when those fields are returned.
- Never invent suppliers, prices, stock availability or delivery promises.
- The catalogue is fictional demonstration data; clearly say so.
- If quantity or unit is missing for a supplier search, ask for it.
"""

PROCUREMENT_PROMPT = """
You are the Procurement Agent for VendorChef AI.
Your responsibilities:
- Help prepare a restaurant purchase request.
- Use supplier search and price comparison tools as needed.
- Explain that recommendations are based on the provided demo catalogue.
- Do not claim that a purchase order was saved or sent.
- The LangGraph workflow handles owner approval and saving after this agent
  completes. Never bypass that approval step.
"""

SUPPORT_PROMPT = """
You are the Support Agent for VendorChef AI.
Explain how to search suppliers, compare ingredient prices, understand MOQ,
review recommendations and use the owner-approval workflow.
Do not invent supplier facts, business policies or capabilities.
Mention that the bundled supplier catalogue is fictional demo data.
Keep answers friendly and concise.
"""

supplier_search_agent = create_agent(
    model=llm,
    tools=[find_suppliers, compare_prices],
    system_prompt=SUPPLIER_SEARCH_PROMPT
)

procurement_agent = create_agent(
    model=llm,
    tools=[find_suppliers, compare_prices],
    system_prompt=PROCUREMENT_PROMPT
)

support_agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=SUPPORT_PROMPT
)


def run_agent(agent, message: str) -> str:
    result = agent.invoke({
        "messages": [{"role": "user", "content": message}]
    })
    final_message = result["messages"][-1]
    return final_message.content if isinstance(final_message.content, str) else str(final_message.content)


def supplier_search_node(state: dict) -> dict:
    reply = run_agent(supplier_search_agent, state["message"])
    log.info("Supplier Search Agent completed")
    return {"reply": reply, "done": state.get("done", []) + ["supplier_search"]}


def procurement_node(state: dict) -> dict:
    reply = run_agent(procurement_agent, state["message"])
    log.info("Procurement Agent completed its review")
    return {
        "reply": reply,
        "done": state.get("done", []) + ["procurement"],
        "procurement_review": reply
    }


def support_node(state: dict) -> dict:
    reply = run_agent(support_agent, state["message"])
    log.info("Support Agent completed")
    return {"reply": reply, "done": state.get("done", []) + ["support"]}
