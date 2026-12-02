import csv
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Create a .env file using .env.example "
        "and add your Groq API key."
    )

llm = ChatGroq(
    model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
    temperature=0,
    max_retries=3
)

SUPPLIER_CSV = BASE_DIR / "data" / "suppliers.csv"
PURCHASE_ORDERS_CSV = BASE_DIR / "data" / "purchase_orders.csv"


def load_suppliers() -> list[dict]:
    """Load the fictional supplier catalogue from CSV."""
    suppliers = []
    with SUPPLIER_CSV.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            suppliers.append({
                "supplier_id": row["supplier_id"],
                "supplier_name": row["supplier_name"],
                "item": row["item"].strip().lower(),
                "unit": row["unit"].strip().lower(),
                "unit_price": float(row["unit_price"]),
                "quality_score": int(row["quality_score"]),
                "delivery_days": int(row["delivery_days"]),
                "reliability": float(row["reliability"]),
                "moq": float(row["moq"])
            })
    return suppliers


SUPPLIERS = load_suppliers()


@tool
def find_suppliers(item: str, quantity: float, unit: str) -> list[dict]:
    """Find suppliers for an ingredient that meet the requested minimum order quantity."""
    return [
        supplier.copy() for supplier in SUPPLIERS
        if supplier["item"] == item.strip().lower()
        and supplier["unit"] == unit.strip().lower()
        and quantity >= supplier["moq"]
    ]


@tool
def compare_prices(item: str) -> list[dict]:
    """Compare all sample supplier prices for an ingredient, including MOQ and delivery details."""
    matches = [s.copy() for s in SUPPLIERS if s["item"] == item.strip().lower()]
    return sorted(matches, key=lambda supplier: supplier["unit_price"])


def recommend_supplier(item: str, quantity: float, unit: str) -> dict | None:
    """Select the lowest-price matching supplier that meets the MOQ."""
    matches = [
        s for s in SUPPLIERS
        if s["item"] == item.strip().lower()
        and s["unit"] == unit.strip().lower()
        and quantity >= s["moq"]
    ]
    if not matches:
        return None
    return min(matches, key=lambda supplier: supplier["unit_price"]).copy()


def save_purchase_order_draft(order: dict) -> str:
    """Save a purchase-order draft. Call only after owner approval in the workflow."""
    fields = [
        "restaurant_name", "item", "quantity", "unit", "needed_by",
        "supplier_id", "supplier_name", "unit_price", "estimated_total", "status"
    ]
    PURCHASE_ORDERS_CSV.parent.mkdir(parents=True, exist_ok=True)
    file_exists = PURCHASE_ORDERS_CSV.exists()
    with PURCHASE_ORDERS_CSV.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if not file_exists:
            writer.writeheader()
        writer.writerow({key: order.get(key, "") for key in fields})
    return str(PURCHASE_ORDERS_CSV)
