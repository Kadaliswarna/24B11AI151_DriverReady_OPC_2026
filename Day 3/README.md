# VendorChef AI – Supplier Intelligence Agent

**Agentic AI Learning Project | Day 3 – Your First Agent with LangChain**

VendorChef AI is a learning prototype designed to help restaurant owners understand and compare ingredient suppliers. It uses a language model and sample supplier records to answer procurement-related questions in a simple conversational way.

The project is built step by step to demonstrate the basics of an AI agent, LangChain, prompt templates, conversation history, and simple testing.

> **Note:** This is an educational prototype. The supplier records are fictional examples. The assistant does not contact suppliers, place orders, or make payments.

## 1. Problem Statement

Restaurants regularly purchase ingredients such as rice, tomatoes, and cooking oil. Comparing supplier prices, quality, delivery time, reliability, and minimum order quantities manually can be time-consuming.

VendorChef AI demonstrates how an AI assistant can help restaurant owners explore supplier information and make more informed comparisons using one chat interface.

## 2. Project Objectives

- Build a conversational assistant for restaurant supplier questions.
- Understand the difference between a chatbot and an AI agent.
- Use LangChain to connect a prompt with a language model.
- Maintain conversation history during a session.
- Test the assistant with sample questions.
- Prepare the foundation for adding supplier tools in the next development stage.

## 3. Main Features

- **Supplier information:** Answers questions using the included sample supplier records.
- **Supplier comparison:** Helps compare listed prices, quality, delivery time, and reliability.
- **Ingredient-based search:** Demonstrates supplier lookup for ingredients such as rice, tomatoes, and cooking oil.
- **Conversational responses:** Uses a Groq-hosted language model to respond to restaurant procurement questions.
- **Prompt instructions:** Uses a system prompt to define the assistant's role and keep responses grounded in the demonstration data.
- **Conversation history:** Maintains a limited conversation history during the running session.
- **Basic testing:** Includes sample test questions to check the assistant's responses.
- **Next-step tool examples:** Introduces Python helper functions for supplier lookup, price comparison, and purchase-order draft preparation.

## 4. Technology Stack

- Python
- Google Colab
- LangChain
- Groq API
- `langchain-groq`
- `langchain-core`
- `StrOutputParser`
- `MessagesPlaceholder`
- CSV for sample test cases

## 5. How the Agent Works

The notebook introduces the basic agent concept through the following flow:

1. The restaurant owner enters a question.
2. The system prompt gives VendorChef AI its role and instructions.
3. LangChain combines the prompt with the user's question and conversation context.
4. The Groq-hosted language model generates a response.
5. The response is displayed to the user and the conversation history can be used in the next turn.
6. Sample test questions are used to check the assistant's behavior.

**Basic flow:** User question → Prompt and conversation context → Language model → Assistant response.

## 6. Sample Supplier Data

The notebook uses fictional demonstration records for ingredients including rice, tomatoes, and cooking oil. The records contain details such as:

- Supplier ID and supplier name
- Ingredient name
- Price and unit
- Quality score
- Delivery time
- Reliability score
- Minimum order quantity (MOQ)

These values are included only to practise building and testing the assistant. They are not real supplier quotations.

## 7. Setup and Run

### Step 1: Open Google Colab

Open [Google Colab](https://colab.research.google.com/) and upload `VendorChef_AI_Day3.ipynb`.

### Step 2: Add your Groq API key

1. Create or sign in to your account at [Groq Console](https://console.groq.com/).
2. Generate an API key.
3. In Google Colab, open the **Secrets** panel.
4. Add a secret named `GROQ_API_KEY`.
5. Paste your API key as the secret value and allow the notebook to access it.

Do not share your API key or commit it to a public GitHub repository.

### Step 3: Run the notebook

Run the cells from top to bottom. The notebook installs the required packages, connects to the Groq model, defines the VendorChef AI prompt, creates the LangChain prompt/model chain, and runs the sample tests.

## 8. Example Questions

Try these questions in the notebook:

```text
Show me the available rice suppliers.
Compare the rice supplier prices.
Which supplier has the fastest delivery for rice?
Compare the quality and reliability of the tomato suppliers.
What information should I check before choosing a supplier?
```

The assistant should base its answers on the sample information provided in the notebook. If a detail is not present in the sample records, it should not invent that information.

## 9. Project Structure

```text
VendorChef-AI/
├── VendorChef_AI_Day3.ipynb
└── README.md
```

## 10. Current Scope and Limitations

- Supplier information is fictional demonstration data.
- The notebook is intended for learning and experimentation in Google Colab.
- The current Day 3 assistant demonstrates a prompt/model chain and conversation context; it is not yet a fully autonomous procurement agent.
- The example agent setup does not connect to live supplier services.
- The assistant does not verify supplier identity, food safety certificates, stock, or current market prices.
- It does not contact suppliers, submit purchase orders, or make payments.
- Any purchase-order preparation shown as a future helper example is only a draft and requires human review and approval.

## 11. Future Enhancements

- Add working tools for supplier search and price comparison.
- Add supplier scoring based on price, quality, delivery time, and reliability.
- Prepare purchase-order drafts with human approval.
- Extract supplier quotations from PDF and image files.
- Store supplier and purchase-history data in a database such as PostgreSQL or Supabase.
- Connect verified supplier data sources.
- Add a web interface for restaurant owners.
- Add authentication, inventory tracking, and supplier performance reports.

## 12. Learning Outcomes

After completing this notebook, you should understand:

- What an AI agent is and how it differs from a basic chatbot.
- The brain, instructions, tools, and memory concepts of an agent.
- The basic LangChain model, prompt template, and chain pattern.
- How to connect a Groq model using LangChain.
- How to maintain conversation history and test an assistant.
- Why tools are needed to move from a simple assistant toward an agent that can perform tasks.

## Author

**Name:** Add your name  
**Institution:** Add your institution  
**GitHub:** Add your repository link
