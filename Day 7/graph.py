from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, recommend_supplier, save_purchase_order


class PurchaseRequest(BaseModel):
    """Purchase request extracted from the restaurant's message."""
    restaurant_name: str = Field(description="Restaurant or business name")
    item: Literal["rice", "tomato", "cooking oil"] = Field(
        description="Ingredient requested. Choose only one supported item."
    )
    quantity: float = Field(description="Quantity requested", gt=0)
    unit: Literal["kg", "litre"] = Field(description="Use kg for rice/tomato and litre for cooking oil")
    needed_by: str = Field(description="Required delivery date or relative date exactly as stated")


class VendorChefState(TypedDict, total=False):
    message: str
    purchase_request: dict
    recommended_supplier: dict
    estimated_total: float
    approved: bool
    reply: str


request_extractor = llm.with_structured_output(PurchaseRequest)


def procurement_intake(state: VendorChefState) -> dict:
    """Procurement Intake: understand the request and prepare a supplier recommendation."""
    request = request_extractor.invoke(state["message"])
    request_data = request.model_dump()

    supplier = recommend_supplier(
        item=request.item,
        quantity=request.quantity,
        unit=request.unit
    )
    if supplier is None:
        raise ValueError("No demo supplier matches this item, unit and minimum order quantity.")

    total = round(float(request.quantity) * float(supplier["unit_price"]), 2)

    return {
        "purchase_request": request_data,
        "recommended_supplier": supplier,
        "estimated_total": total
    }


def owner_approval(state: VendorChefState) -> dict:
    """Pause here. No purchase record is saved until the owner says yes."""
    decision = interrupt({
        "question": "Approve this purchase request?",
        "purchase_request": state["purchase_request"],
        "recommended_supplier": state["recommended_supplier"],
        "estimated_total": state["estimated_total"]
    })
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def operations(state: VendorChefState) -> dict:
    """Operations: save only an owner-approved purchase order record."""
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
    save_purchase_order(order)

    return {
        "reply": (
            f"Purchase request approved and saved as a draft. "
            f"{request['quantity']} {request['unit']} of {request['item']} "
            f"from {supplier['supplier_name']}. Estimated total: "
            f"Rs {state['estimated_total']}. No order was sent to the supplier."
        )
    }


def decline(state: VendorChefState) -> dict:
    """Decline path: do not save a purchase order."""
    return {
        "reply": (
            "Purchase request was not approved. No purchase-order record was saved "
            "and no supplier was contacted."
        )
    }


def after_approval(state: VendorChefState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(VendorChefState)
builder.add_node("procurement_intake", procurement_intake)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "procurement_intake")
builder.add_edge("procurement_intake", "owner_approval")
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"}
)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

graph = builder.compile(checkpointer=InMemorySaver())
