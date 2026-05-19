import os
import json
import asyncio
from datetime import datetime
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, CommandHandler
from telegram.constants import ParseMode

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "8819611990:AAFJ0an6qPp16SsLvvd6omyVFYZVBhNyXGM")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "669291506")
SCHEDULE_URL = None

async def start_cmd(update, context):
    await update.message.reply_text(
        "IP Tijdlijn Review Bot actief!\n\n"
        "Je ontvangt hier concept-posts ter controle.\n"
        "Gebruik /status om alle pending posts te zien."
    )

async def status_cmd(update, context):
    await update.message.reply_text("Status: Bot draait 24/7 in de cloud. Verstuur reviews via opencode.")

async def approve_callback(update, context):
    query = update.callback_query
    await query.answer()
    data = query.data
    if data.startswith("approve_"):
        post_id = data.replace("approve_", "")
        await query.edit_message_text(f"AKKOORD - {post_id} wordt ingepland.")
    elif data.startswith("reject_"):
        post_id = data.replace("reject_", "")
        await query.edit_message_text(f"GEWEIGERD - {post_id} blijft in concept.")

def run_bot():
    port = int(os.environ.get("PORT", 10000))
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("status", status_cmd))
    app.add_handler(CallbackQueryHandler(approve_callback))
    print("Bot gestart op Render.com - luistert 24/7")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    run_bot()
