import asyncio
import logging
import os
import uuid

from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, CallbackQueryHandler,
    ContextTypes, filters
)
from langgraph.types import Command
from langgraph.errors import GraphRecursionError

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(os.path.join(BASE_DIR, "team.log"), encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True
)
log = logging.getLogger("vendorchef")

from team import graph  # noqa: E402 - tools.py loads environment before graph is used

OWNER_CHAT_ID = int(os.getenv("OWNER_CHAT_ID", "0"))
pending = {}  # thread_id -> customer chat ID; in-memory demo only


def run_graph(payload, thread_id):
    config = {
        "configurable": {"thread_id": thread_id},
        "recursion_limit": 15
    }
    return graph.invoke(payload, config=config)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to VendorChef AI! I can search sample suppliers, compare "
        "ingredient prices, and prepare purchase-order drafts for owner approval. "
        "The bundled supplier catalogue is fictional demo data."
    )


async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Your Telegram chat ID is: {update.effective_chat.id}\n"
        "Give this ID to the project owner only if you are configuring the owner account."
    )


async def on_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    chat_id = update.effective_chat.id
    user_message = update.message.text.strip()
    if not user_message:
        return

    # The owner role is determined only by the configured Telegram chat ID.
    if chat_id == OWNER_CHAT_ID:
        user_message = "Owner: " + user_message

    thread_id = str(uuid.uuid4())
    await context.bot.send_chat_action(chat_id=chat_id, action="typing")

    try:
        result = await asyncio.to_thread(
            run_graph, {"message": user_message, "done": []}, thread_id
        )
    except GraphRecursionError:
        await update.message.reply_text(
            "The request took longer than expected. Please try again with a shorter request."
        )
        return
    except Exception:
        log.exception("Telegram request failed")
        await update.message.reply_text(
            "Sorry, I could not process that request. Please check the project logs and try again."
        )
        return

    if "__interrupt__" in result:
        approval_data = result["__interrupt__"][0].value
        request = approval_data["purchase_request"]
        supplier = approval_data["recommended_supplier"]

        if OWNER_CHAT_ID == 0:
            await update.message.reply_text(
                "Owner approval is required, but OWNER_CHAT_ID is not configured. "
                "Ask the project owner to set it in .env."
            )
            return

        pending[thread_id] = chat_id
        keyboard = InlineKeyboardMarkup([[
            InlineKeyboardButton("Approve draft", callback_data=f"yes|{thread_id}"),
            InlineKeyboardButton("Decline", callback_data=f"no|{thread_id}")
        ]])
        summary = (
            "VENDORCHEF - OWNER APPROVAL REQUIRED\n\n"
            f"Restaurant: {request['restaurant_name']}\n"
            f"Ingredient: {request['quantity']} {request['unit']} {request['item']}\n"
            f"Recommended supplier: {supplier['supplier_name']} ({supplier['supplier_id']})\n"
            f"Unit price: Rs {supplier['unit_price']}\n"
            f"Estimated total: Rs {approval_data['estimated_total']}\n"
            f"MOQ: {supplier['moq']} {supplier['unit']}\n"
            f"Estimated delivery: {supplier['delivery_days']} day(s)\n"
            f"Needed by: {request['needed_by']}\n\n"
            "Fictional demo catalogue. Approval saves a draft only; it does not place an order."
        )
        try:
            await context.bot.send_message(
                chat_id=OWNER_CHAT_ID, text=summary, reply_markup=keyboard
            )
            await update.message.reply_text(
                "Your purchase request is ready and has been sent to the owner for approval. "
                "I will message you after the owner responds."
            )
        except Exception:
            pending.pop(thread_id, None)
            log.exception("Could not send approval request to owner")
            await update.message.reply_text(
                "I prepared the request, but could not reach the owner Telegram account. "
                "Please contact the owner."
            )
        return

    await update.message.reply_text(result.get("reply", "Request completed."))


async def on_approval_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if query.from_user.id != OWNER_CHAT_ID:
        await query.answer("Only the configured owner can approve this draft.", show_alert=True)
        return
    await query.answer()

    try:
        answer, thread_id = query.data.split("|", 1)
    except ValueError:
        await query.edit_message_text("Invalid approval request.")
        return

    customer_chat_id = pending.pop(thread_id, None)
    if customer_chat_id is None:
        await query.edit_message_text(
            query.message.text + "\n\nThis request is no longer pending. "
            "The bot may have restarted, or it may already have been handled."
        )
        return

    try:
        result = await asyncio.to_thread(
            run_graph, Command(resume=answer), thread_id
        )
        await query.edit_message_text(
            query.message.text + ("\n\nAPPROVED" if answer == "yes" else "\n\nDECLINED")
        )
        await context.bot.send_message(
            chat_id=customer_chat_id,
            text=result.get("reply", "The owner has processed your request.")
        )
    except Exception:
        log.exception("Could not resume owner approval")
        await context.bot.send_message(
            chat_id=customer_chat_id,
            text="The owner response was received, but the workflow could not finish. "
                 "Please contact the owner and check team.log."
        )


def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is missing from .env")
    if OWNER_CHAT_ID == 0:
        log.warning("OWNER_CHAT_ID is not configured. Approval messages cannot be routed.")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("myid", myid))
    app.add_handler(CallbackQueryHandler(on_approval_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_message))
    log.info("VendorChef AI Telegram bot is starting")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
