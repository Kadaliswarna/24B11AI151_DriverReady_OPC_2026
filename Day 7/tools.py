import csv
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Keep your real API key in .env. Never paste it directly into Python files.
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)

# Fictional supplier data for learning and demonstration only.
SUPPLIERS = [
    {
        "supplier_id": "S001", "supplier_name": "FreshFarm Traders",
        "item": "rice", "unit": "kg", "unit_price": 55,
        "quality_score": 5, "delivery_days": 2, "reliability": 4.8, "moq": 25
    },
    {
        "supplier_id": "S002", "supplier_name": "GreenBasket Wholesale",
        "item": "rice", "unit": "kg", "unit_price": 52,
        "quality_score": 4, "delivery_days": 5, "reliability": 4.1, "moq": 20
    },
    {
        "supplier_id": "S003", "supplier_name": "DailyNeeds Suppliers",
        "item": "rice", "unit": "kg", "unit_price": 57,
        "quality_score": 5, "delivery_days": 1, "reliability": 4.7, "moq": 10
    },
    {
        "supplier_id": "S004", "supplier_name": "FreshFarm Traders",
        "item": "tomato", "unit": "kg", "unit_price": 28,
        "quality_score": 5, "delivery_days": 1, "reliability": 4.8, "moq": 10
    },
    {
        "supplier_id": "S005", "supplier_name": "MarketLink Wholesale",
        "item": "tomato", "unit": "kg", "unit_price": 24,
        "quality_score": 3, "delivery_days": 3, "reliability": 3.9, "moq": 20
    },
    {
        "supplier_id": "S006", "supplier_name": "DailyNeeds Suppliers",
        "item": "cooking oil", "unit": "litre", "unit_price": 125,
        "quality_score": 4, "delivery_days": 2, "reliability": 4.7, "moq": 5
    }
]


def find_suppliers(item: str, quantity: float, unit: str) -> list[dict]:
    """Return demo suppliers matching the item, unit and minimum order quantity."""
    return [
        supplier.copy()
        for supplier in SUPPLIERS
        if supplier["item"] == item.lower()
        and supplier["unit"] == unit.lower()
        and quantity >= supplier["moq"]
    ]


def recommend_supplier(item: str, quantity: float, unit: str) -> dict | None:
    """Choose the lowest-price matching demo supplier that meets its MOQ."""
    matches = find_suppliers(item, quantity, unit)
    if not matches:
        return None
    return min(matches, key=lambda supplier: supplier["unit_price"])


def save_purchase_order(order: dict, path: str = "data/purchase_orders.csv") -> None:
    """Append one owner-approved draft record to a CSV file."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    is_new = not os.path.exists(path)
    fields = [
        "restaurant_name", "item", "quantity", "unit", "needed_by",
        "supplier_id", "supplier_name", "unit_price", "estimated_total", "status"
    ]
    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if is_new:
            writer.writeheader()
        writer.writerow(order)
