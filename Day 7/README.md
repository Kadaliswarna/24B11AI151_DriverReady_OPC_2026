# VendorChef AI — Day 7 (VS Code, hand-offs and owner approval)

This project follows the same Day 7 structure as the Sweet Crumbs tutorial, adapted to the **VendorChef AI – Supplier Intelligence Agent** use case.

## 1. Same structure, VendorChef roles

| Tutorial example | VendorChef AI |
|---|---|
| Customer message | Restaurant purchase request |
| Sales & Support | Procurement Intake |
| Cake order (Pydantic model) | PurchaseRequest (Pydantic model) |
| Owner approval | Restaurant owner approval |
| Operations saves order | Operations saves approved purchase-request draft |
| `data/orders.csv` | `data/purchase_orders.csv` |

## 2. Workflow

`START → procurement_intake → owner_approval → (yes: operations / no: decline) → END`

- **Procurement Intake:** extracts the restaurant, ingredient, quantity, unit and required date; then selects a matching demo supplier.
- **Owner Approval:** pauses the graph using `interrupt()`.
- **Operations:** saves a draft record only after approval.
- **Decline:** ends without saving a purchase-order record.

## 3. Project files

```text
VendorChef_AI_Day7_Same_Structure/
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── data/
└── tests/
```

## 4. Setup on Windows 11 / VS Code

Open this folder in VS Code, then open Terminal → New Terminal.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a file named `.env` by copying `.env.example`, then replace the placeholder with a **new** Groq API key:

```text
GROQ_API_KEY=your_new_key
```

Run:

```bash
python app.py
```

## 5. Example request

```text
I am managing Green Leaf Restaurant. I need 30 kg rice by tomorrow.
```

The model extracts the request. The program chooses a matching supplier from the local demo catalogue and shows the owner an approval summary.

- Enter `yes`: the approved draft is appended to `data/purchase_orders.csv`.
- Enter `no`: no purchase record is saved.

## 6. Important learning points

- `PurchaseRequest` is the structured hand-off between the intake and approval steps.
- `InMemorySaver()` stores graph checkpoints while this Python process is running.
- A unique `thread_id` is created for each purchase request.
- `interrupt()` pauses the graph; `Command(resume=answer)` continues the same thread.
- Saving happens in a separate Operations node after the approval decision. Do not save before `interrupt()`.

## 7. Limitations of this learning version

- Supplier catalogue and prices are fictional sample data, not live market quotes.
- The program does not contact suppliers, place actual orders, transfer money or verify delivery.
- It saves an owner-approved **draft record**, not a real purchase order sent to a supplier.
- `InMemorySaver` is not durable across application restarts.
- The request extractor expects the supported ingredient and required details. It does not yet ask follow-up questions for missing fields.
- This Day 7 version is focused on the approval workflow; it does not include the Day 5 RAG knowledge base or Day 6 multi-agent router.

## 8. Security

Never upload `.env`, API keys, service-account credentials or `.venv` to GitHub. The uploaded reference ZIP contained a populated environment file; if that key was real, revoke it in the provider dashboard and create a new one. This project includes only `.env.example`.
