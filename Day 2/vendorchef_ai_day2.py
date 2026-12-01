# -*- coding: utf-8 -*-
"""
VendorChef AI – Supplier Intelligence Agent
Agentic AI – Day 2 | Google Colab prototype

A restaurant procurement assistant that compares ingredient suppliers,
checks delivery and quality information, recommends purchasing options,
and prepares purchase-order drafts for human approval.

Setup:
1. Add GROQ_API_KEY to Google Colab Secrets.
2. Run this file/cells in Google Colab.
3. Supplier records below are DEMO DATA. Replace them with verified suppliers.
"""

# 1. Install libraries (run in Google Colab)
# !pip install -q openai ipywidgets

# 2. Connect to Groq API
from openai import OpenAI
from google.colab import userdata
import json
import functools
import time
import ipywidgets as widgets
from IPython.display import display, clear_output

api_key = userdata.get("GROQ_API_KEY")
if not api_key:
    raise ValueError("Add GROQ_API_KEY in Google Colab Secrets.")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

MODEL_NAME = "openai/gpt-oss-120b"
print("VendorChef AI connected!")


# 3. Demo restaurant requirements and supplier information
# Replace these examples with real, verified supplier quotations.
INGREDIENTS = {
    "rice": {"unit": "kg", "required_quantity": 100},
    "tomato": {"unit": "kg", "required_quantity": 30},
    "cooking oil": {"unit": "litre", "required_quantity": 20},
}

SUPPLIERS = [
    {
        "supplier_id": "S001",
        "name": "FreshFarm Traders",
        "ingredient": "rice",
        "price": 55,
        "unit": "kg",
        "quality": 5,
        "delivery_days": 2,
        "reliability": 4.8,
        "minimum_order": 25
    },
    {
        "supplier_id": "S002",
        "name": "GreenBasket Wholesale",
        "ingredient": "rice",
        "price": 52,
        "unit": "kg",
        "quality": 4,
        "delivery_days": 5,
        "reliability": 4.1,
        "minimum_order": 20
    },
    {
        "supplier_id": "S003",
        "name": "DailyNeeds Suppliers",
        "ingredient": "rice",
        "price": 57,
        "unit": "kg",
        "quality": 5,
        "delivery_days": 1,
        "reliability": 4.7,
        "minimum_order": 10
    },
    {
        "supplier_id": "S004",
        "name": "FreshFarm Traders",
        "ingredient": "tomato",
        "price": 28,
        "unit": "kg",
        "quality": 5,
        "delivery_days": 1,
        "reliability": 4.8,
        "minimum_order": 10
    },
    {
        "supplier_id": "S005",
        "name": "MarketLink Wholesale",
        "ingredient": "tomato",
        "price": 24,
        "unit": "kg",
        "quality": 3,
        "delivery_days": 3,
        "reliability": 3.9,
        "minimum_order": 20
    },
    {
        "supplier_id": "S006",
        "name": "DailyNeeds Suppliers",
        "ingredient": "cooking oil",
        "price": 125,
        "unit": "litre",
        "quality": 4,
        "delivery_days": 2,
        "reliability": 4.7,
        "minimum_order": 5
    },
]


# 4. Define VendorChef AI system instructions
SYSTEM_PROMPT = """
ROLE:
You are VendorChef AI, a helpful restaurant supplier intelligence assistant.

YOUR TASKS:
- Help restaurant owners compare ingredient supplier quotations.
- Explain price, quality, delivery time, reliability, and minimum order.
- Explain recommendations returned by the supplier analysis functions.
- Help prepare purchase-order drafts for human review.

RULES:
1. Use only the supplier information and analysis provided by the application.
2. Never invent supplier names, prices, stock, certifications, or delivery promises.
3. Clearly state that the supplier records are demo data when relevant.
4. Do not claim an order was placed or a supplier was contacted.
5. Never place an order or make a payment. A human must approve every purchase.
6. If information is missing, say that it is not available.
7. Keep replies clear, practical, and concise.
8. Support Telugu if the user asks for it.
"""
print("System prompt created!")


# 5. Classify the restaurant owner's intent
def classify_intent(message: str) -> str:
    messages = [
        {
            "role": "system",
            "content": (
                "Classify the message into exactly one category: "
                "supplier_search, price_compare, supplier_recommendation, "
                "purchase_order, supplier_complaint, general. "
                "Return only the category."
            )
        },
        {"role": "user", "content": "Show suppliers who sell rice."},
        {"role": "assistant", "content": "supplier_search"},
        {"role": "user", "content": "Compare rice prices from all suppliers."},
        {"role": "assistant", "content": "price_compare"},
        {"role": "user", "content": "Which supplier is best for tomatoes?"},
        {"role": "assistant", "content": "supplier_recommendation"},
        {"role": "user", "content": "Prepare an order for 50 kg rice."},
        {"role": "assistant", "content": "purchase_order"},
        {"role": "user", "content": "My supplier delivered damaged vegetables."},
        {"role": "assistant", "content": "supplier_complaint"},
        {"role": "user", "content": message}
    ]

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0,
        messages=messages
    )
    category = response.choices[0].message.content.strip().lower()
    allowed = {
        "supplier_search", "price_compare", "supplier_recommendation",
        "purchase_order", "supplier_complaint", "general"
    }
    return category if category in allowed else "general"


# 6. Supplier Discovery Agent
def find_suppliers(ingredient: str) -> list:
    ingredient = ingredient.lower().strip()
    return [
        supplier for supplier in SUPPLIERS
        if supplier["ingredient"] == ingredient
    ]


# 7. Price Analysis Agent
def compare_prices(ingredient: str) -> dict:
    matches = find_suppliers(ingredient)
    if not matches:
        return {"message": f"No supplier records found for {ingredient}."}

    ranked = sorted(matches, key=lambda item: item["price"])
    return {
        "ingredient": ingredient,
        "unit": ranked[0]["unit"],
        "suppliers": ranked,
        "lowest_price": ranked[0]["price"],
        "lowest_price_supplier": ranked[0]["name"]
    }


# 8. Supplier Evaluation Agent
def recommend_supplier(ingredient: str, quantity: int = None) -> dict:
    matches = find_suppliers(ingredient)
    if not matches:
        return {"message": f"No supplier records found for {ingredient}."}

    if quantity is None:
        quantity = INGREDIENTS.get(
            ingredient.lower(), {}
        ).get("required_quantity", 1)

    eligible = [
        supplier for supplier in matches
        if quantity >= supplier["minimum_order"]
    ]

    if not eligible:
        return {
            "message": "No listed supplier meets the minimum order quantity.",
            "required_quantity": quantity,
            "suppliers": matches
        }

    # Transparent demo scoring: price, quality, delivery and reliability.
    # Scores are illustrative and can be adjusted for a real restaurant.
    min_price = min(s["price"] for s in eligible)
    max_price = max(s["price"] for s in eligible)
    price_range = max(max_price - min_price, 1)

    for supplier in eligible:
        price_score = 1 - (
            (supplier["price"] - min_price) / price_range
        )
        quality_score = supplier["quality"] / 5
        delivery_score = 1 / supplier["delivery_days"]
        reliability_score = supplier["reliability"] / 5

        supplier["demo_score"] = round(
            40 * price_score
            + 30 * quality_score
            + 15 * delivery_score
            + 15 * reliability_score,
            2
        )

    ranked = sorted(
        eligible,
        key=lambda item: item["demo_score"],
        reverse=True
    )
    best = ranked[0]

    return {
        "ingredient": ingredient,
        "quantity": quantity,
        "unit": best["unit"],
        "recommended_supplier": best,
        "ranked_suppliers": ranked,
        "estimated_total": round(best["price"] * quantity, 2),
        "note": "Recommendation uses an illustrative weighted score, not verified supplier performance."
    }


# 9. Purchase Order Agent – creates a draft only
def create_purchase_order_draft(
    ingredient: str,
    quantity: int,
    supplier_id: str
) -> dict:
    matches = [
        s for s in SUPPLIERS
        if s["ingredient"] == ingredient.lower()
        and s["supplier_id"] == supplier_id.upper()
    ]

    if not matches:
        return {"error": "Supplier or ingredient was not found."}

    supplier = matches[0]
    if quantity < supplier["minimum_order"]:
        return {
            "error": (
                f"Minimum order for this supplier is "
                f"{supplier['minimum_order']} {supplier['unit']}."
            )
        }

    return {
        "status": "DRAFT – awaiting restaurant owner approval",
        "supplier": supplier["name"],
        "supplier_id": supplier["supplier_id"],
        "ingredient": ingredient,
        "quantity": quantity,
        "unit": supplier["unit"],
        "unit_price": supplier["price"],
        "estimated_total": round(quantity * supplier["price"], 2),
        "delivery_estimate_days": supplier["delivery_days"],
        "message": "This is only a draft. No order has been placed."
    }


# 10. Complaint Extraction Agent – extracts structured details
def extract_supplier_complaint(message: str) -> dict:
    prompt = """
Extract supplier-related complaint information.
Return ONLY valid JSON with these keys:
{
  "restaurant_name": "string or null",
  "supplier_name": "string or null",
  "ingredient": "string or null",
  "issue": "string",
  "priority": "low, medium or high"
}
Do not invent missing information. Use null when unknown.
"""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": message}
        ]
    )

    content = response.choices[0].message.content.strip()
    # Handle a model response wrapped in a JSON code fence.
    content = content.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"error": "The model did not return valid JSON."}


# 11. Logging decorator
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        print("Running:", func.__name__)
        result = func(*args, **kwargs)
        print("Execution time:", round(time.time() - start, 4), "seconds")
        return result
    return wrapper


@log_call
def get_ingredient_requirement(ingredient: str) -> dict:
    return INGREDIENTS.get(
        ingredient.lower(),
        {"message": "No saved requirement for this ingredient."}
    )


# 12. Coordinator Agent – routes requests to specialist functions
class VendorChefAgent:
    def __init__(self, system_prompt, max_turns=5):
        self.system_prompt = system_prompt
        self.max_turns = max_turns
        self.reset()

    def reset(self):
        self.history = [
            {"role": "system", "content": self.system_prompt}
        ]

    def run_tools(self, message: str, intent: str):
        lower_message = message.lower()

        if intent in ("supplier_search", "price_compare",
                      "supplier_recommendation"):
            ingredient = next(
                (name for name in INGREDIENTS if name in lower_message),
                None
            )
            if ingredient is None:
                return {
                    "message": (
                        "Please mention an ingredient, such as rice, "
                        "tomato, or cooking oil."
                    )
                }

            if intent == "supplier_search":
                return {"suppliers": find_suppliers(ingredient)}

            if intent == "price_compare":
                return compare_prices(ingredient)

            return recommend_supplier(ingredient)

        if intent == "purchase_order":
            # This demo accepts a simple format such as:
            # "prepare order 50 kg rice from S001"
            import re
            quantity_match = re.search(r"(\d+)\s*(kg|litre|litres|liter|liters)", lower_message)
            ingredient = next(
                (name for name in INGREDIENTS if name in lower_message),
                None
            )
            supplier_match = re.search(r"\bS\d{3}\b", message, re.IGNORECASE)

            if not quantity_match or not ingredient or not supplier_match:
                return {
                    "message": (
                        "To prepare a draft, write for example: "
                        "'Prepare order 50 kg rice from S001'."
                    )
                }

            quantity = int(quantity_match.group(1))
            supplier_id = supplier_match.group(0)
            return create_purchase_order_draft(
                ingredient, quantity, supplier_id
            )

        if intent == "supplier_complaint":
            return extract_supplier_complaint(message)

        return {
            "available_ingredients": list(INGREDIENTS.keys()),
            "help": (
                "Ask me to find suppliers, compare prices, recommend a "
                "supplier, prepare a purchase-order draft, or record a complaint."
            )
        }

    def chat(self, message: str) -> str:
        if not message.strip():
            return "Please enter a message."

        intent = classify_intent(message)
        tool_result = self.run_tools(message, intent)

        self.history.append({
            "role": "user",
            "content": message
        })

        context = (
            f"Detected intent: {intent}\n"
            f"Application analysis result (JSON): "
            f"{json.dumps(tool_result, default=str)}\n"
            "Explain this result to the restaurant owner. Do not add facts "
            "that are not present in the result. Mention demo data where relevant."
        )

        messages = [self.history[0]]
        messages += self.history[1:][-(self.max_turns * 2):]
        messages.append({"role": "user", "content": context})

        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=messages,
                temperature=0.2
            )
            reply = response.choices[0].message.content or ""
        except Exception as error:
            print("API error:", error)
            reply = "Sorry, VendorChef AI is temporarily unavailable."

        self.history.append({
            "role": "assistant",
            "content": reply
        })
        return reply


agent = VendorChefAgent(SYSTEM_PROMPT)
print("VendorChef AI Agent Ready!")


# 13. Quick tests
print("\n--- Supplier search test ---")
print(json.dumps(find_suppliers("rice"), indent=2))

print("\n--- Price comparison test ---")
print(json.dumps(compare_prices("rice"), indent=2))

print("\n--- Supplier recommendation test ---")
print(json.dumps(recommend_supplier("rice", 100), indent=2))

print("\n--- Purchase order draft test ---")
print(json.dumps(
    create_purchase_order_draft("rice", 50, "S001"),
    indent=2
))


# 14. Interactive chat interface for Google Colab
chat_output = widgets.Output()

message_input = widgets.Text(
    placeholder="Ask about rice suppliers, prices, or purchase orders...",
    layout=widgets.Layout(width="75%")
)

send_button = widgets.Button(
    description="Send",
    button_style="primary"
)

reset_button = widgets.Button(
    description="Reset Chat",
    button_style="warning"
)


def send_message(button):
    message = message_input.value.strip()
    if not message:
        return

    message_input.value = ""
    with chat_output:
        print("You:", message)
        print("VendorChef AI:", agent.chat(message))
        print("-" * 60)


def reset_chat(button):
    agent.reset()
    with chat_output:
        clear_output()
        print("Chat history reset.")


send_button.on_click(send_message)
reset_button.on_click(reset_chat)
message_input.on_submit(send_message)

display(widgets.HTML(
    "<h2>🍽️ VendorChef AI – Supplier Intelligence Agent</h2>"
))
display(widgets.HTML(
    "<p>Compare suppliers, analyze ingredient prices, and prepare "
    "purchase-order drafts for approval.</p>"
))
display(chat_output)
display(widgets.HBox([
    message_input,
    send_button,
    reset_button
]))


# 15. Try these sample questions
# - Show me rice suppliers.
# - Compare rice prices.
# - Which supplier do you recommend for rice?
# - Prepare order 50 kg rice from S001.
# - My supplier delivered damaged tomatoes.
# - What can you help me with?


# Concepts demonstrated:
# - Groq API and system prompts
# - Intent classification
# - Specialist agent/tool functions
# - Supplier discovery and price comparison
# - Weighted supplier recommendation
# - Structured complaint extraction using JSON
# - Purchase order draft generation (human approval required)
# - Logging decorator
# - Conversation memory
# - Interactive ipywidgets chat interface

# IMPORTANT:
# This is a learning prototype using fictional sample supplier data.
# It does not connect to real suppliers, verify prices, send purchase orders,
# make payments, or guarantee delivery. A restaurant owner must verify
# supplier details and approve every purchase.
