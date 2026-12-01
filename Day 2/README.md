# VendorChef AI – Supplier Intelligence Agent

**Agentic AI – Day 2 | Restaurant Procurement Assistant**

VendorChef AI is a learning prototype that helps restaurant owners compare ingredient suppliers, analyze quotations, evaluate supplier options, and prepare purchase-order drafts for human approval.

The project uses a Groq-hosted language model with Python functions that perform supplier discovery, price comparison, supplier recommendation, and complaint extraction.

## Problem Statement

Restaurants buy ingredients such as rice, vegetables, and cooking oil from different suppliers. Comparing prices, quality, delivery times, and minimum order quantities manually can take time and may lead to poor purchasing decisions.

VendorChef AI brings these details together and provides structured supplier comparisons and recommendations.

## Main Features

- **Supplier discovery:** Finds suppliers for an ingredient from the sample supplier records.
- **Price comparison:** Lists supplier quotations and identifies the lowest listed price.
- **Supplier evaluation:** Compares price, quality, delivery time, and reliability using an illustrative weighted score.
- **Supplier recommendation:** Recommends an eligible supplier for a requested ingredient and quantity.
- **Purchase-order draft:** Prepares a purchase-order draft for review; it does not place an order.
- **Complaint extraction:** Converts a supplier complaint into structured JSON.
- **Intent classification:** Classifies requests such as supplier search, price comparison, recommendation, purchase order, and complaint.
- **Conversation memory:** Retains a limited chat history during the session.
- **Interactive chat:** Provides a simple chat interface using `ipywidgets`.

## Technology Stack

- Python
- Google Colab
- Groq API
- OpenAI Python SDK (configured with Groq's compatible API endpoint)
- `ipywidgets`
- JSON
- Python standard libraries: `time`, `functools`, and `re`

## Agent Workflow

1. The restaurant owner enters a request.
2. The intent classifier identifies the request category.
3. The coordinator routes the request to the relevant function.
4. Specialist functions search supplier records, compare prices, evaluate suppliers, prepare a purchase-order draft, or extract complaint details.
5. The result is passed to the language model to explain to the restaurant owner.
6. The assistant returns a concise response in the chat interface.

## Specialist Agents / Functions

| Agent or function | Responsibility |
|---|---|
| Supplier Discovery | Finds sample suppliers for an ingredient |
| Price Analysis | Compares listed supplier prices |
| Supplier Evaluation | Scores eligible suppliers using price, quality, delivery, and reliability |
| Purchase Order | Creates a draft for human approval |
| Complaint Extraction | Extracts complaint details into JSON |
| Coordinator Agent | Classifies and routes the user's request |

## Sample Supplier Data

The prototype includes fictional demonstration quotations for rice, tomatoes, and cooking oil. Each supplier record contains fields such as:

- Supplier ID and name
- Ingredient
- Price and unit
- Quality score
- Delivery time in days
- Reliability score
- Minimum order quantity

The sample values are for testing only and must not be treated as real market quotations.

## Setup and Run

### 1. Open Google Colab

Open [Google Colab](https://colab.research.google.com/) and upload `VendorChef_AI_Day2.py`, or create a new notebook and paste the Python code into a code cell.

### 2. Install dependencies

Run this in a Colab code cell:

```python
!pip install -q openai ipywidgets
```

### 3. Add your Groq API key

1. Get an API key from [Groq Console](https://console.groq.com/).
2. In Google Colab, open the **Secrets** panel.
3. Add a secret named `GROQ_API_KEY`.
4. Paste your API key as its value.
5. Allow the notebook to access the secret.

Keep your API key private. Do not paste it into source code or commit it to a public repository.

### 4. Run the code

Run the code cells in order. The notebook connects to Groq, loads the sample supplier records, creates the agent, runs example tests, and displays the interactive chat interface.

> The supplied Python file imports `google.colab.userdata`, so it is designed for Google Colab. For a local Python environment, replace the Colab Secrets access with a secure environment-variable method and adapt the interactive interface if needed.

## Example Questions

Try these questions in the VendorChef AI chat:

```text
Show me rice suppliers.
Compare rice prices.
Which supplier is best for rice?
Prepare order 50 kg rice from S001.
My supplier delivered damaged tomatoes.
What can you help me with?
```

For a purchase-order draft, include the quantity, ingredient, and supplier ID. Example:

```text
Prepare order 50 kg rice from S001.
```

## Supplier Recommendation Logic

The demonstration recommendation function uses an illustrative weighted score based on:

- Price
- Quality rating
- Delivery time
- Reliability rating

The weights are defined in the Python code. The score is a prototype decision aid, not a validated supplier-performance model. Restaurant owners should verify supplier details and choose the final supplier themselves.

## Project Structure

```text
VendorChef-AI/
├── VendorChef_AI_Day2.py
└── README.md
```

## Limitations and Safety

- Supplier records and quotations are fictional sample data.
- The prototype does not search the internet or connect to real supplier databases.
- It does not verify supplier identity, food safety certifications, product quality, stock, or current prices.
- It does not contact suppliers, send purchase orders, make payments, or guarantee delivery.
- Purchase orders are drafts only and require human review and approval.
- The recommendation score is illustrative and should be calibrated and tested before business use.
- The prototype is a learning project, not a production procurement platform.

## Future Improvements

- Connect verified local suppliers and live quotation sources.
- Store suppliers, quotations, purchase history, and inventory in PostgreSQL or Supabase.
- Add quotation upload and extraction from PDF or image files.
- Add price-history tracking and ingredient demand forecasting.
- Add supplier performance tracking based on verified order history.
- Add authentication and separate dashboards for restaurant owners and suppliers.
- Add human-approved purchase-order sending and order-status tracking.
- Build a production web interface using React and FastAPI.

## Author

Add your name, institution, and project links here.
