import json
import logging
from typing import Literal

from pydantic import BaseModel, Field
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, recommend_supplier, save_purchase_order_draft, send_owner_email
from agents import supplier_search_node, procurement_node, support_node

log = logging.getLogger("vendorchef")


class VendorChefState(TypedDict, total=False):
    message: str
    reply: str
    done: list[str]
    next: str
    purchase_request: dict
    recommended_supplier: dict
    estimated_total: float
    approved: bool
    procurement_review: str


class Decision(BaseModel):
    next: Literal["supplier_search", "procurement", "support", "FINISH"] = Field(
        description="The specialist agent to execute next"
    )
    reason: str = Field(description="Short explanation for the routing decision")


class PurchaseRequest(BaseModel):
    restaurant_name: str = Field(description="Restaurant or business name")
    item: Literal["rice", "tomato", "cooking oil"] = Field(
        description="Ingredient requested from the supported catalogue"
    )
    quantity: float = Field(gt=0, description="Requested quantity")
    unit: Literal["kg", "litre"] = Field(
        description="Use kg for rice and tomato; litre for cooking oil"
    )
    needed_by: str = Field(description="Required delivery date or date phrase from the user")


supervisor_llm = llm.with_structured_output(Decision)
request_extractor = llm.with_structured_output(PurchaseRequest)

SUPERVISOR_PROMPT = """
You are the supervisor of VendorChef AI, a restaurant procurement assistant.
Choose exactly one specialist:
- supplier_search: user asks to find suppliers, search availability in the demo
  catalogue, or compare ingredient prices.
- procurement: user asks for a supplier recommendation or wants to prepare
  a purchase request / purchase-order draft.
- support: general questions about VendorChef, its workflow, or how to use it.
- FINISH: the requested specialist task has already been completed.

Do not route to an agent listed in done.
Do not claim a supplier was contacted or an order was placed.
"""


def supervisor(state: VendorChefState) -> dict:
    done = state.get("done", [])

    # Deterministic hand-off after a procurement specialist has prepared its review.
    if "procurement" in done and state.get("purchase_request"):
        nxt, reason = "owner_approval", "Procurement review ready; owner approval is required"
    elif any(agent in done for agent in ("supplier_search", "support")):
        nxt, reason = "FINISH", "The specialist has completed the request"
    else:
        decision = supervisor_llm.invoke([
            ("system", SUPERVISOR_PROMPT),
            ("human", json.dumps({"message": state["message"], "done": done}))
        ])
        nxt, reason = decision.next, decision.reason

    log.info("Supervisor -> %s (%s)", nxt, reason)
    return {"next": nxt}


def route(state: VendorChefState) -> str:
    return state["next"]


def prepare_purchase_request(state: VendorChefState) -> dict:
    request = request_extractor.invoke(state["message"])
    supplier = recommend_supplier(request.item, request.quantity, request.unit)
    if supplier is None:
        raise ValueError(
            "No demo supplier meets the requested item, unit and minimum order quantity."
        )
    total = round(request.quantity * supplier["unit_price"], 2)
    log.info("Procurement recommendation prepared for %s", request.item)
    return {
        "purchase_request": request.model_dump(),
        "recommended_supplier": supplier,
        "estimated_total": total
    }


def procurement_workflow_node(state: VendorChefState) -> dict:
    # First run the procurement specialist, then deterministically structure and
    # validate the request for the approval checkpoint.
    agent_result = procurement_node(state)
    structured = prepare_purchase_request(state)
    return {**agent_result, **structured}


def owner_approval(state: VendorChefState) -> dict:
    decision = interrupt({
        "question": "Approve this purchase-order draft?",
        "purchase_request": state["purchase_request"],
        "recommended_supplier": state["recommended_supplier"],
        "estimated_total": state["estimated_total"],
        "note": "Fictional supplier demo data. No supplier will be contacted."
    })
    approved = str(decision).strip().lower() in ("yes", "y", "approve", "approved")
    return {"approved": approved}


def operations(state: VendorChefState) -> dict:
    request = state["purchase_request"]
    supplier = state["recommended_supplier"]
    order = {
        "restaurant_name": request["restaurant_name"],
        "item": request["item"],
        "quantity": request["quantity"],
        "unit": request["unit"],
        "needed_by": request["needed_by"],
        "supplier_id": supplier["supplier_id"],
        "supplier_name": supplier["supplier_name"],
        "unit_price": supplier["unit_price"],
        "estimated_total": state["estimated_total"],
        "status": "OWNER_APPROVED_DRAFT"
    }
    saved_to = save_purchase_order_draft(order)
    email_body = (
        "VendorChef AI - Owner-approved purchase-order draft\n\n"
        f"Restaurant: {request['restaurant_name']}\n"
        f"Item: {request['quantity']} {request['unit']} {request['item']}\n"
        f"Supplier: {supplier['supplier_name']} ({supplier['supplier_id']})\n"
        f"Unit price: Rs {supplier['unit_price']}\n"
        f"Estimated total: Rs {state['estimated_total']}\n"
        f"Needed by: {request['needed_by']}\n"
        f"Saved to: {saved_to}\n\n"
        "Demo note: supplier catalogue values are fictional. This is a draft only; "
        "no supplier was contacted and no purchase was placed."
    )
    email_sent = send_owner_email(
        f"VendorChef purchase draft - {request['restaurant_name']}",
        email_body
    )
    log.info("Owner-approved draft saved to %s; email_sent=%s", saved_to, email_sent)
    return {
        "reply": (
            "Owner approved the purchase request and the draft was saved. "
            f"{request['quantity']} {request['unit']} {request['item']} from "
            f"{supplier['supplier_name']}; estimated total Rs {state['estimated_total']}. "
            f"Record location: {saved_to}. "
            + ("Owner email notification sent. " if email_sent else "Email notification was not sent (not configured or unavailable). ")
            + "This is only a draft; no supplier was contacted and no order was placed."
        )
    }


def decline(state: VendorChefState) -> dict:
    log.info("Owner declined the purchase request")
    return {
        "reply": "The request was declined. No purchase-order draft was saved and no supplier was contacted."
    }


def after_approval(state: VendorChefState) -> str:
    return "operations" if state.get("approved") else "decline"


builder = StateGraph(VendorChefState)
builder.add_node("supervisor", supervisor)
builder.add_node("supplier_search", supplier_search_node)
builder.add_node("procurement", procurement_workflow_node)
builder.add_node("support", support_node)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "supervisor")
builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "supplier_search": "supplier_search",
        "procurement": "procurement",
        "support": "support",
        "owner_approval": "owner_approval",
        "FINISH": END
    }
)

# Specialist agents hand control back to the Supervisor.
builder.add_edge("supplier_search", "supervisor")
builder.add_edge("procurement", "supervisor")
builder.add_edge("support", "supervisor")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"}
)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

graph = builder.compile(checkpointer=InMemorySaver())
