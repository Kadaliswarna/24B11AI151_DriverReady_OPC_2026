# VendorChef AI -- Day 4

## Tools, Structured Output and Google Sheets

**Project:** VendorChef AI -- Supplier Intelligence Agent\
**Use case:** Restaurant procurement and supplier comparison\
**Notebook:** `VendorChef_AI_Day4.ipynb`\
**Environment:** Google Colab\
**LLM provider:** Groq\
**Framework:** LangChain

------------------------------------------------------------------------

## 1. Project overview

VendorChef AI is a learning prototype for a restaurant supplier
intelligence assistant. It helps a restaurant owner search for
ingredient suppliers, compare prices, receive a supplier recommendation,
convert a natural-language purchase request into validated fields, and
save a purchase-order draft to Google Sheets.

Day 4 extends the earlier VendorChef prototype by giving the agent tools
and a way to save structured draft records.

## 2. What VendorChef AI can do

-   **Find suppliers:** Search the demo supplier list for rice, tomato,
    or cooking oil.
-   **Compare prices:** Sort listed suppliers from the lowest price to
    the highest price.
-   **Recommend a supplier:** Calculate an illustrative score using
    price, quality, delivery time, and reliability.
-   **Extract a purchase request:** Use the Groq model and Pydantic to
    turn a message into a checked request.
-   **Save a purchase-order draft:** Write a draft row to a Google Sheet
    when the owner explicitly requests it and provides the required
    details.
-   **Show the agent trace:** Inspect the messages, tool calls, tool
    results, and final response.

## 3. Technology stack

  Technology                    Purpose
  ----------------------------- -------------------------------------------
  Python                        Main programming language
  Google Colab                  Notebook environment
  Groq                          LLM API provider
  `openai/gpt-oss-20b`          Model used through `ChatGroq`
  LangChain                     Agent and tool framework
  Pydantic                      Validate structured purchase-request data
  gspread                       Create and update Google Sheets
  Google Colab authentication   Authorize access to Google Sheets

## 4. Project workflow

1.  The restaurant owner asks VendorChef AI a question.
2.  The Groq model interprets the request and chooses an appropriate
    tool.
3.  LangChain calls the selected Python function.
4.  The tool searches or analyzes the demo supplier records.
5.  For a purchase request, the model extracts structured fields and
    Pydantic validates them.
6.  If the owner explicitly requests a draft and the required details
    are available, VendorChef AI saves a draft row in Google Sheets.
7.  The agent explains the result and the trace can be inspected.

## 5. Demo supplier data

The notebook contains fictional example records:

  -----------------------------------------------------------------------------------------
  Ingredient   Supplier          Price Unit      Quality   Delivery   Reliability   Minimum
                                                                                      order
  ------------ ------------- --------- ------- --------- ---------- ------------- ---------
  Rice         FreshFarm           ₹55 kg            5/5     2 days         4.8/5     25 kg
               Traders                                                            
               (S001)                                                             

  Rice         GreenBasket         ₹52 kg            4/5     5 days         4.1/5     20 kg
               Wholesale                                                          
               (S002)                                                             

  Rice         DailyNeeds          ₹57 kg            5/5      1 day         4.7/5     10 kg
               Suppliers                                                          
               (S003)                                                             

  Tomato       FreshFarm           ₹28 kg            5/5      1 day         4.8/5     10 kg
               Traders                                                            
               (S004)                                                             

  Tomato       MarketLink          ₹24 kg            3/5     3 days         3.9/5     20 kg
               Wholesale                                                          
               (S005)                                                             

  Cooking oil  DailyNeeds         ₹125 litre         4/5     2 days         4.7/5  5 litres
               Suppliers                                                          
               (S006)                                                             
  -----------------------------------------------------------------------------------------

These values are for learning and testing only. They are not verified
market quotations or real supplier performance records.

## 6. Tools included

  -----------------------------------------------------------------------
  Tool                                Purpose
  ----------------------------------- -----------------------------------
  `find_suppliers`                    Finds demo suppliers for an
                                      ingredient

  `compare_prices`                    Compares suppliers by listed price

  `recommend_supplier`                Ranks eligible suppliers using the
                                      demo scoring formula

  `save_purchase_order_draft`         Validates and saves a draft
                                      purchase order to Google Sheets
  -----------------------------------------------------------------------

The agent is created using LangChain's `create_agent` and the tools are
exposed using LangChain's `@tool` decorator.

## 7. How to run the project in Google Colab

### Requirements

-   A Google account
-   A Groq API key
-   The `VendorChef_AI_Day4.ipynb` notebook
-   Internet access while running the notebook

### Step 1 -- Open the notebook

1.  Open [Google Colab](https://colab.research.google.com/).
2.  Choose **File → Upload notebook**.
3.  Upload `VendorChef_AI_Day4.ipynb`.

### Step 2 -- Add your Groq API key

1.  Open [Groq Console](https://console.groq.com/keys) and create an API
    key.
2.  In Colab, open the **Secrets** panel using the key icon on the left.
3.  Add a secret named `GROQ_API_KEY`.
4.  Paste your API key as its value.
5.  Enable notebook access for this secret.

Do not paste your API key into public code or commit it to GitHub.

### Step 3 -- Run the notebook

Run the notebook cells from top to bottom.

The first code cell installs the required packages, reads the Groq key
from Colab Secrets, initializes the Groq chat model, and asks you to
authenticate your Google account for Sheets access.

When Google asks for permission, sign in with the account you want to
use for the spreadsheet and authorize access.

### Step 4 -- Open the Google Sheet

The notebook creates or opens a spreadsheet named:

`VendorChef Purchase Order Drafts`

It creates a worksheet named **Purchase Order Drafts** and adds column
headings if the sheet is empty. The notebook prints the spreadsheet URL
after connecting.

### Step 5 -- Test VendorChef AI

Run the supplier-search and comparison examples first. Try these
questions:

-   `Show me the suppliers who sell rice.`
-   `Compare rice prices from all suppliers.`
-   `Which supplier do you recommend for 50 kg rice?`
-   `Show me tomato suppliers.`
-   `Compare cooking oil prices.`
-   `Which supplier is best for 30 kg tomatoes?`
-   `Find suppliers for onions.`

### Step 6 -- Test saving a draft

Only when you want to test writing to your spreadsheet, run the optional
draft example:

`Prepare a purchase order draft for 50 kg rice from supplier S001. Requested by Ravi.`

Then open the Google Sheet and check the new row. This action saves a
draft record only.

## 8. Google Sheets draft columns

The sheet stores these fields:

-   `draft_id`
-   `requested_by`
-   `ingredient`
-   `quantity`
-   `unit`
-   `supplier_id`
-   `supplier_name`
-   `unit_price`
-   `estimated_total`
-   `delivery_days`
-   `status`

The status indicates that the record is a draft awaiting review.

## 9. Example questions for testing

  -----------------------------------------------------------------------
  User question                       Expected agent task
  ----------------------------------- -----------------------------------
  Show me tomato suppliers.           Find tomato supplier records

  Compare cooking oil prices.         Sort cooking oil suppliers by price

  Which supplier is best for 30 kg    Run the supplier recommendation
  tomatoes?                           tool

  Prepare a draft for 50 kg rice from Validate details and save a draft
  S001.                               row

  Prepare a draft for 5 kg rice from  Check and report the supplier's
  S002.                               minimum order

  Find suppliers for onions.          Explain that no onion records are
                                      available

  Prepare a draft for rice.           Ask for missing purchase details
  -----------------------------------------------------------------------

## 10. Day 4 concepts demonstrated

-   Tools and function calling
-   LangChain `@tool`
-   LangChain `create_agent`
-   Groq chat model integration
-   Pydantic structured output and validation
-   Google Colab authentication
-   Google Sheets integration using `gspread`
-   Agent trace inspection
-   Human approval for purchase drafts

## 11. Limitations and safety

-   Supplier information is fictional demo data.
-   Prices, quality, reliability, delivery estimates, and minimum order
    quantities are not verified.
-   The recommendation score is an illustrative formula, not proof of
    supplier performance.
-   The notebook does not contact suppliers, check live stock, place
    orders, or make payments.
-   A Google Sheets entry is only a purchase-order draft.
-   A restaurant owner must verify supplier details and approve every
    purchase before any real-world action.

Before using this prototype for real procurement, replace the sample
records with verified supplier quotations and add suitable
authentication, access controls, audit logging, and human approval.

## 12. Your 30% practice

1.  Add a new ingredient and at least two demo suppliers.
2.  Create a tool such as `check_minimum_order`.
3.  Test Pydantic with quantity `0` and an unsupported ingredient.
4.  Create a purchase-order draft and verify its row in Google Sheets.
5.  Read the agent trace and count the tool calls.

------------------------------------------------------------------------

**VendorChef AI -- Day 4**\
*Tools, structured output and Google Sheets for restaurant supplier
intelligence.*
