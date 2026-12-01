import uuid
from langgraph.types import Command
from graph import graph


def main():
    print("\n=== VendorChef AI | Supplier Intelligence Agent ===")
    print("Example: Need 30 kg rice for tomorrow for Green Leaf Restaurant.")
    print("Type 'quit' to stop.\n")

    while True:
        message = input("Restaurant request: ").strip()
        if message.lower() == "quit":
            break
        if not message:
            print("Please enter a request.\n")
            continue

        # One thread for each purchase request.
        config = {"configurable": {"thread_id": str(uuid.uuid4())}}

        try:
            result = graph.invoke({"message": message}, config)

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
                    f"Supplier: {supplier['supplier_name']} | "
                    f"Unit price: Rs {supplier['unit_price']} | "
                    f"Estimated total: Rs {approval['estimated_total']} | "
                    f"Needed by: {request['needed_by']}"
                )
                print("Note: Supplier catalogue is fictional demo data.")
                answer = input("Approve this purchase request? (yes/no): ").strip().lower()

                result = graph.invoke(Command(resume=answer), config)

            print("\nVendorChef:", result.get("reply", "Request completed."))
            print()

        except Exception as error:
            print("\nVendorChef: I couldn't process that request.")
            print("Please include restaurant name, item, quantity, unit and required date.")
            print("Technical detail:", error, "\n")


if __name__ == "__main__":
    main()
