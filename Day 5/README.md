# VendorChef AI – Day 5: Memory and RAG

## Project Overview
VendorChef AI is a learning/demo assistant for restaurant procurement. Day 5 adds:
- Conversation memory so the agent can remember earlier messages within a chat session.
- Procurement knowledge lookup using Retrieval-Augmented Generation (RAG).
- Supplier search, price comparison, and recommendation tools.
- A single LangChain agent that can use both supplier tools and the knowledge-search tool.

> **Important:** Supplier records and procurement policies in this notebook are fictional demo data. The notebook does not contact suppliers, place orders, or make payments. Always verify information and obtain human approval before taking procurement action.

## Day 5 Learning Objectives
By completing this notebook, you will practise:
1. Loading procurement knowledge documents.
2. Creating embeddings and storing them in ChromaDB.
3. Retrieving relevant chunks for a user's question.
4. Connecting retrieval to an agent as a tool.
5. Maintaining separate conversation histories with `thread_id`.
6. Inspecting the agent's saved state.

## Technology Stack
- Python
- Google Colab
- Groq API
- LangChain and LangGraph
- ChromaDB
- Pydantic
- PyMuPDF (optional PDF text extraction)

## Notebook Setup
1. Download `VendorChef_AI_Day5.ipynb`.
2. Open [Google Colab](https://colab.research.google.com/).
3. Select **File → Upload notebook** and upload the notebook.
4. In Colab, open **Secrets** (key icon) and add a secret named `GROQ_API_KEY`.
5. Enable notebook access to that secret.
6. Run the cells from top to bottom.

The notebook uses the Groq model configured in its setup cell. If the model name is unavailable to your account, replace it with a model currently supported by your Groq account.

## What the Notebook Builds

### 1. Supplier demo data
The notebook defines sample supplier records for ingredients such as rice, tomatoes, and cooking oil. These records are for practising the workflow only; they are not live supplier quotes.

### 2. Procurement knowledge base
It creates example knowledge documents covering topics such as:
- Purchase approval
- Supplier verification
- Quality inspection
- Invoice and payment checks
- Damaged goods and returns
- Minimum order quantity (MOQ)
- Demo-data limitations

### 3. RAG with ChromaDB
The notebook:
1. Splits knowledge text into smaller chunks.
2. Creates embeddings for the chunks.
3. Stores the chunks and metadata in a ChromaDB collection.
4. Embeds a user's question and retrieves relevant chunks.
5. Uses the retrieved context to help the agent answer procurement questions.

### 4. Agent tools
The agent can use tools to:
- Find suppliers for an ingredient.
- Compare supplier prices.
- Recommend a supplier based on the demo records.
- Search procurement knowledge with RAG.

### 5. Conversation memory
The notebook uses a LangGraph checkpointer and a `thread_id` to keep separate conversation histories. For example, `restaurant_ravi` and `restaurant_sravani` represent different demo chat sessions. Reuse the same thread ID to continue a conversation; use a different ID for a separate session.

### 6. Optional PDF knowledge upload
An optional section lets you upload a procurement/SOP PDF, extract its text with PyMuPDF, split it into chunks, and add those chunks to ChromaDB.

Use relevant documents such as supplier policies, purchase procedures, or quality-check SOPs. `The_Little_Lantern.pdf` is a story and is not relevant to VendorChef procurement knowledge, so it is not included as a knowledge source. The basic PDF extraction example does not perform OCR on scanned-only pages.

## Example Questions to Test
Try these after running the notebook:

- `Find suppliers for rice.`
- `Compare the rice supplier prices.`
- `Recommend a supplier for tomatoes.`
- `What checks should be completed before approving a new supplier?`
- `What should the restaurant do if delivered vegetables are damaged?`
- `What is the purchase approval process?`
- `Remember that this restaurant prefers reliable suppliers.`
- `What supplier preference did I mention?`

For memory testing, ask a question in one thread ID, then ask a follow-up using the **same** thread ID. Switch to another thread ID and check that its conversation is separate.

## Troubleshooting
- **Missing API key:** Confirm the Colab Secret is named exactly `GROQ_API_KEY` and notebook access is enabled.
- **Package/import error:** Run the installation cell, then rerun the affected cell. If imports still fail, restart the Colab runtime and run cells from the beginning.
- **Groq model error:** Check the model name against the models available to your Groq account.
- **Empty or weak retrieval:** Add relevant procurement content, check that the documents were inserted into the ChromaDB collection, and try a more specific question.
- **PDF text is missing:** The PDF may contain scanned images. The optional extraction code does not OCR scanned-only pages.

## Day 5 Completion Checklist
- [ ] Installed the required packages.
- [ ] Configured the Groq API key in Colab Secrets.
- [ ] Created the VendorChef procurement knowledge base in ChromaDB.
- [ ] Tested retrieval with procurement questions.
- [ ] Tested supplier tools.
- [ ] Tested conversation memory using separate thread IDs.
- [ ] Tested the agent's RAG knowledge-search tool.
- [ ] Inspected the agent state.
- [ ] (Optional) Added a relevant procurement PDF.

## Next Step
For Day 6, extend VendorChef AI with the next workshop concept while keeping the same restaurant-procurement use case.
