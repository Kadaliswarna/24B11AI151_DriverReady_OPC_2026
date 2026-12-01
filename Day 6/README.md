# VendorChef AI – Day 6: Workflows, Planning and LangGraph

## Project overview
Day 6 extends the VendorChef AI restaurant-procurement assistant from Day 5. It uses a LangGraph workflow to classify a restaurant user's message and route it to a focused agent.

## What you will build
The workflow has three routes:

1. **Supplier route** – finds listed suppliers, compares demo prices, and recommends a supplier using the notebook's sample records.
2. **Policy route** – answers procurement questions using the Day 5 ChromaDB knowledge base and RAG tool.
3. **Other route** – responds to greetings or requests outside the supplier and policy categories.

The workflow is:

`START → classify → supplier / policy / other → END`

## Day 6 concepts covered
- Workflow vs agent
- Chain-of-Thought, ReAct, and Plan-and-Execute
- Structured intent classification with Pydantic
- LangGraph shared state using `TypedDict`
- Nodes and edges
- Conditional routing with `add_conditional_edges`
- Graph compilation and visualization
- Streaming node updates and testing each route
- Focused agents with limited tools

## Technology stack
- Python and Google Colab
- Groq API with `ChatGroq`
- LangChain agents and tools
- LangGraph `StateGraph`
- ChromaDB for procurement knowledge retrieval
- Pydantic for structured intent output

## Setup instructions
1. Download `VendorChef_AI_Day6.ipynb`.
2. Open [Google Colab](https://colab.research.google.com/).
3. Choose **File → Upload notebook** and upload the notebook.
4. Open the **Secrets** panel (key icon).
5. Add a secret named `GROQ_API_KEY` and enable notebook access.
6. Run all cells from top to bottom.

The notebook reuses the Day 5 setup, sample supplier records, ChromaDB collection, and tools. It is designed to be run as a complete notebook rather than by running only the new graph cells.

## Example questions
### Supplier route
- `Find suppliers for rice.`
- `Compare the prices of tomato suppliers.`
- `Recommend a supplier for 30 kg of rice.`
- `Which listed supplier has the shortest delivery time for rice?`

### Procurement policy route
- `Who must approve a purchase before an order is placed?`
- `What should staff do if cooking oil arrives in damaged packaging?`
- `What checks should be completed before onboarding a supplier?`

### Other route
- `Hi VendorChef!`
- `What can you help me with?`

## Important limitations
- Supplier records and procurement policies are fictional learning/demo data, not live market information.
- The notebook does not contact suppliers, verify current prices or stock, create or place orders, approve purchases, or make payments.
- A recommendation is only a demo suggestion. The restaurant must independently verify suppliers and terms.
- Purchase approval by the restaurant owner or an authorized manager remains mandatory.
- The Day 6 graph handles each message independently; it does not add conversation memory to this graph. Day 5's memory example remains separate. The workshop material introduces graph checkpointing and owner approval in the next stage.

## Troubleshooting
- **GROQ_API_KEY error:** Check the exact secret name and enable notebook access.
- **Import error:** Run the installation cell. If necessary, restart the Colab runtime and run all cells again.
- **Model error:** Check that the configured Groq model is available to your account.
- **Wrong route:** Improve the intent description in the `VendorChefIntent` class and test the message again.
- **Graph image not displayed:** The online diagram renderer may be unavailable. The notebook catches this error; the graph can still be invoked and streamed.

## Day 6 completion checklist
- [ ] Groq connection works.
- [ ] Day 5 supplier and RAG tools load.
- [ ] Intent classifier returns `supplier`, `policy`, or `other`.
- [ ] Supplier agent can search and compare demo suppliers.
- [ ] Policy agent answers using retrieved procurement knowledge.
- [ ] All three graph paths run.
- [ ] Graph diagram is displayed, if the renderer is available.
- [ ] I tested my own messages and inspected node updates.

## Expected result
VendorChef AI now has a LangGraph workflow that routes restaurant procurement requests to the appropriate focused agent.
