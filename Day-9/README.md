# VendorChef AI — Day 9 Capstone

## What Day 9 adds

This continues the Day 8 **VendorChef AI – Supplier Intelligence Agent** project.

- **Telegram adapter (`bot.py`)**: customers send supplier and procurement requests from Telegram.
- **Owner approval buttons**: the configured owner receives an approval card with Approve draft / Decline buttons.
- **Google Sheets adapter (`tools.py`)**: owner-approved purchase-order drafts are appended to a Google Sheet.
- **CSV fallback**: if Google Sheets is not configured or unavailable, the draft is saved to `data/purchase_orders.csv`.
- **Gmail notification**: after an approved draft is saved, an email summary is sent to the configured owner.
- **Day 8 team preserved**: supervisor routing and supplier-search/procurement/support agents remain in place. The operations node in `team.py` calls the new persistence and email adapters.

## Important demo limitation

The supplier CSV contains fictional demonstration records and prices. This project does not verify live supplier stock or market prices, contact suppliers, transfer money, or place real purchase orders. Owner approval saves a draft only.

## Project structure

```text
VendorChef_AI_Day9_Telegram_Capstone/
├── agents.py
├── team.py
├── tools.py
├── main.py                 # Day 8 terminal interface is retained
├── bot.py                  # Day 9 Telegram interface
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── data/
│   └── suppliers.csv
└── tests/
    └── test_suppliers.py
```

Create these locally when setting up integrations:
- `.env` — your private API keys and configuration
- `credentials.json` — Google service-account credentials

Do not upload either file to GitHub.

## 1. Open in VS Code

Extract the ZIP, open the extracted folder in VS Code, and open a terminal in that folder.

## 2. Create and activate a virtual environment (Windows)

```powershell
py -m venv .venv
.venv\Scripts\activate
```

## 3. Install packages

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Configure Groq

Copy `.env.example` to `.env` and add your Groq API key.

```powershell
copy .env.example .env
```

Keep all credentials private.

## 5. Create the Telegram bot

1. Open Telegram and search for `@BotFather`.
2. Send `/newbot` and follow the instructions.
3. Copy the bot token into `TELEGRAM_BOT_TOKEN` in `.env`.
4. Start a chat with your new bot and send `/start`.
5. To find your Telegram chat ID, send `/myid`. Put the owner's ID in `OWNER_CHAT_ID`.
6. The bot uses the configured owner chat ID to authorize approval buttons. A customer cannot become the owner by typing `Owner:`.

## 6. Configure Google Sheets (optional but recommended)

1. In Google Cloud Console, create/select a project.
2. Enable the Google Sheets API and Google Drive API.
3. Create a service account and download its JSON key.
4. Save the key in the project root as `credentials.json`.
5. Open the target Google Sheet and share it with the service account's `client_email` address as an Editor.
6. Copy the spreadsheet ID from its URL into `SHEET_ID` in `.env`.

If the sheet integration is missing or fails, the app writes the approved draft to `data/purchase_orders.csv` instead.

## 7. Configure Gmail (optional)

1. Use a personal Gmail account with 2-Step Verification enabled.
2. Create a Google App Password from your Google Account security settings, if the account allows it.
3. Put the Gmail address in `GMAIL_ADDRESS`, the App Password in `GMAIL_APP_PASSWORD`, and the destination owner address in `OWNER_EMAIL`.
4. Do not use your normal Gmail password.

If Gmail is not configured or sending fails, the saved purchase-order draft remains saved and the error is recorded in `team.log`.

## 8. Run the Telegram bot

```powershell
python bot.py
```

Keep the terminal running. Open Telegram and message your bot.

Example supplier search:

```text
Find suppliers for 25 kg rice
```

Example price comparison:

```text
Compare prices for rice
```

Example procurement request:

```text
Prepare a purchase request for 25 kg rice for Green Leaf Restaurant by Friday
```

The owner receives an approval card. Tapping **Approve draft** saves the purchase-order draft and triggers the email notification. Tapping **Decline** does not save the draft.

## 9. Run the Day 8 terminal version

You can still use the original command-line interface:

```powershell
python main.py
```

## 10. Test

```powershell
pytest -q
```

Python syntax check:

```powershell
python -m compileall .
```

## Known limitations to record for Day 10

- The LangGraph checkpointer is `InMemorySaver`, and Telegram's `pending` approval map is also in memory. If the bot process restarts while an approval is waiting, that pending approval cannot be resumed. A production deployment should use durable checkpoint storage and a persistent pending-request store.
- This is a demo Telegram bot; it is not deployed as a 24/7 production service.
- Add rate limits, input validation, audit trails, retries and stronger operational monitoring before real business use.
- Supplier catalogue entries are fictional and must be replaced with verified supplier data before any real procurement decision.

## Day 9 architecture

```text
Customer Telegram chat
        |
        v
     bot.py
        |
        v
  Day 8 LangGraph team
  Supervisor + specialist agents
        |
        v
 Procurement recommendation
        |
        v
 Owner approval buttons (Telegram)
        |
     Approve?
      /    \
    No      Yes
    |        |
 Decline   Operations
             |
       Google Sheets
       (CSV fallback)
             |
          Gmail
       owner notice
```
