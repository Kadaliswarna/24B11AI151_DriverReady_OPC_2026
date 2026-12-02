# Day 8: Supervisor-Routed Multi-Agent Team (VendorChef AI)

## Overview

Day 8 adapts the Supervisor-Routed Multi-Agent System pattern to **VendorChef AI – Supplier Intelligence Agent** using LangGraph, LangChain, and Groq.

A central Supervisor routes each restaurant procurement request to a specialist agent. The agents share workflow state, use procurement tools, return results to the Supervisor, and avoid repeating work already completed in the same request.

The system supports supplier discovery, ingredient price comparison, supplier recommendation, and purchase-order draft preparation. The included supplier dataset is fictional demonstration data.

## Folder Structure

```text
Day-8/
├── VendorChef/
│   ├── main.py                 # Interactive CLI, logging and recursion guard
│   ├── team.py                 # Shared state, supervisor and LangGraph workflow
│   ├── agents.py               # Supplier Search, Procurement and Support agents
│   ├── tools.py                # Groq model, supplier catalog and procurement tools
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example            # Environment variable template
│   ├── .gitignore              # Excludes secrets, logs and generated data
│   └── data/
│       └── suppliers.csv       # Fictional supplier dataset
└── README.md
```

## Key Concepts and Implementation

### 1. Shared State Contract (`VendorChefState`)

The shared state in `VendorChef/team.py` carries request information between the workflow nodes:

```python
class VendorChefState(TypedDict, total=False):
    message: str       # User's procurement request
    reply: str         # Specialist agent response
    done: list[str]    # Agents that already completed
    next: str          # Supervisor routing decision
```

### 2. Supervisor Node and Structured Routing

The Supervisor uses a structured decision to route a request to one of these destinations:

- `supplier_search` – find suppliers and compare ingredient prices.
- `procurement` – evaluate options and prepare a purchase-order draft.
- `support` – answer general questions about VendorChef.
- `FINISH` – end the workflow after the relevant specialist has completed.

The Supervisor checks the shared `done` list to avoid repeatedly invoking an agent that has already completed its task. Specialist nodes return to the Supervisor, which then ends the workflow.

### 3. Specialized Agents

| Agent | Tools | Responsibilities |
|---|---|---|
| **Supplier Search Agent** | `find_suppliers`, `compare_prices` | Finds suppliers for an ingredient and presents sample prices, units, MOQ, delivery time, quality and reliability information. |
| **Procurement Agent** | `find_suppliers`, `compare_prices`, `recommend_supplier`, `save_purchase_order_draft` | Reviews supplier choices for a requested ingredient and quantity, recommends a suitable option, and prepares a purchase-order draft. |
| **Support Agent** | None | Explains the application and procurement workflow without inventing supplier facts or business policies. |

### 4. Procurement Tools and Supplier CSV

Supplier information is loaded from `data/suppliers.csv`. Expected fields are:

- `supplier_id`
- `supplier_name`
- `item`
- `unit`
- `unit_price`
- `quality_score`
- `delivery_days`
- `reliability`
- `moq`

Main tool responsibilities:

- **`find_suppliers(item)`** – find sample suppliers for an ingredient.
- **`compare_prices(item)`** – compare supplier unit prices and related details.
- **`recommend_supplier(item, quantity)`** – recommend an eligible supplier that meets the minimum order quantity.
- **`save_purchase_order_draft(...)`** – save a purchase-order draft only after the required owner-approval step.

The sample supplier details are fictional. They are not live market prices, verified supplier offers, or confirmed availability.

### 5. CLI Runtime, Logging and Recursion Protection

The command-line application accepts user requests, creates a unique `thread_id` for each request, logs execution to `team.log`, and applies a LangGraph recursion limit. Errors are handled so the application can return a useful message rather than failing silently.

## Supervisor Multi-Agent Flow

```mermaid
flowchart TD
    START([START]) --> SUP[Supervisor Node]
    SUP -->|supplier_search| SEARCH[Supplier Search Agent]
    SUP -->|procurement| PROC[Procurement Agent]
    SUP -->|support| SUPPORT[Support Agent]
    SUP -->|FINISH| END([END])
    SEARCH -->|reply and done state| SUP
    PROC -->|reply and done state| SUP
    SUPPORT -->|reply and done state| SUP
```

## Setup and Execution

### 1. Open the VendorChef folder

Open a terminal in `Day-8/VendorChef`.

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Groq API key

Create a local `.env` file in the `VendorChef` folder, based on `.env.example`:

```env
GROQ_API_KEY=your-groq-api-key
```

Do not commit `.env` or share your API key. Keep it excluded through `.gitignore`.

### 5. Run the application

```bash
python main.py
```

Enter a procurement request at the prompt. Type `quit` to exit.

## Example Requests

```text
Find suppliers for rice.
Compare prices for tomato.
Recommend a supplier for 25 kg of rice.
Prepare a purchase-order draft for 10 litres of cooking oil.
Explain how VendorChef AI helps with restaurant procurement.
```

Use ingredient names and units supported by the current supplier CSV.

## Owner Approval and Safety

- A supplier recommendation is not a purchase.
- A purchase-order draft is not a confirmed supplier order.
- The approval step must occur before the draft is saved.
- The application does not contact suppliers, transfer money, or place real orders.
- Sample prices, quality scores, reliability scores, delivery times, and MOQs are fictional.
- Review the selected supplier and draft before using them in a real business process.

## Testing Checklist

1. Supplier search returns records matching the requested ingredient.
2. Price comparison uses values from the supplier CSV.
3. Supplier recommendations respect the minimum order quantity.
4. A completed specialist is not invoked repeatedly for the same request.
5. A purchase-order draft is not saved before owner approval.
6. Errors are logged without exposing API credentials.

## Future Enhancements

- Integrate verified supplier databases or supplier APIs.
- Add PostgreSQL or MongoDB for persistent procurement records.
- Add user authentication and owner/manager roles.
- Add purchase history, budget limits, and spending analytics.
- Add supplier performance and delivery tracking.
- Build a Streamlit dashboard.
- Add automated tests for routing, MOQ validation, and approval enforcement.

## Project Details

- **Project:** VendorChef AI – Supplier Intelligence Agent
- **Day:** Day 8 – Supervisor-Routed Multi-Agent Team
- **Domain:** Agentic AI / Restaurant Procurement
- **Frameworks:** LangGraph and LangChain
- **LLM Provider:** Groq

---

*This README is tailored to the VendorChef AI Day-8 use case. Keep implementation-specific filenames, tool signatures, model configuration, and run commands aligned with the code in your project folder.*
