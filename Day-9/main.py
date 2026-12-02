import logging
import uuid

from langgraph.errors import GraphRecursionError
from langgraph.types import Command

from team import graph


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler("team.log", encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True
)

print("=" * 58)
print("          VENDORCHEF AI")
print("      SUPPLIER INTELLIGENCE AGENT")
print("     Supervisor-Routed Multi-Agent Team")
print("=" * 58)
print("Ask about suppliers, compare ingredient prices, or prepare a purchase request.")
print("Example: Prepare a purchase request for 25 kg rice for Green Leaf Restaurant by Friday.")
print("Type 'quit' to exit.\n")

while True:
    message = input("Restaurant: ").strip()

    if message.lower() == "quit":
        print("Thank you for using VendorChef AI!")
        break
    if not message:
        continue

    config = {
        "configurable": {"thread_id": str(uuid.uuid4())},
        "recursion_limit": 15
    }

    try:
        result = graph.invoke({"message": message, "done": []}, config=config)

        if "__interrupt__" in result:
            approval = result["__interrupt__"][0].value
            request = approval["purchase_request"]
            supplier = approval["recommended_supplier"]

            print("\nOWNER APPROVAL REQUIRED")
            print(
                f"Restaurant: {request['restaurant_name']} | "
                f"Item: {request['item']} | "
                f"Quantity: {request['quantity']} {request['unit']}"
            )
            print(
                f"Recommended supplier: {supplier['supplier_name']} "
                f"({supplier['supplier_id']})"
            )
            print(
                f"Unit price: Rs {supplier['unit_price']} | "
                f"Estimated total: Rs {approval['estimated_total']}"
            )
            print(
                f"MOQ: {supplier['moq']} | Delivery estimate: "
                f"{supplier['delivery_days']} day(s) | "
                f"Needed by: {request['needed_by']}"
            )
            print("Catalogue note: fictional demonstration data only.")
            answer = input("Approve draft? (yes/no): ").strip().lower()

            result = graph.invoke(Command(resume=answer), config=config)

        print("\nVendorChef AI:", result.get("reply", "Request completed."))
        print()

    except GraphRecursionError:
        print("\nVendorChef AI: The workflow took longer than expected. Please try again.\n")
    except Exception:
        logging.getLogger("vendorchef").exception("Request processing failed")
        print(
            "\nVendorChef AI: I couldn't process that request. "
            "For purchase requests, include restaurant name, supported item, "
            "quantity, unit and required date.\n"
        )
