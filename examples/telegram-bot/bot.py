"""Telegram bot example: Free Fire lookup + code redeem via FF API PANEL.

Setup:
    pip install -r requirements.txt
    cp .env.example .env     # fill in the values, then export them
    python bot.py

Commands:
    /id <uid>               look up a Free Fire player
    /redeem <uid> <code>    redeem a Free Fire code (spends a real code!)

SECURITY: only Telegram user IDs in ALLOWED_USER_IDS can use the bot, so
strangers cannot spend your balance. Never commit your .env file.
"""
import asyncio
import json
import os
import sys

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from ff_api import FFApi  # noqa: E402

api = FFApi()
ALLOWED = {int(x) for x in os.environ.get("ALLOWED_USER_IDS", "").split(",") if x.strip()}


def allowed(update: Update) -> bool:
    return bool(update.effective_user) and update.effective_user.id in ALLOWED


def pretty(data) -> str:
    text = json.dumps(data, indent=2, ensure_ascii=False)
    return text[:3500]  # Telegram message limit is 4096


async def cmd_id(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    if not allowed(update):
        return await update.message.reply_text("Not authorized.")
    if not ctx.args:
        return await update.message.reply_text("Usage: /id <uid>")
    data = await asyncio.to_thread(api.lookup, ctx.args[0])
    await update.message.reply_text(pretty(data))


async def cmd_redeem(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    if not allowed(update):
        return await update.message.reply_text("Not authorized.")
    if len(ctx.args) != 2:
        return await update.message.reply_text("Usage: /redeem <uid> <code>")
    await update.message.reply_text("Processing…")
    status, data = await asyncio.to_thread(api.redeem, ctx.args[0], ctx.args[1])
    await update.message.reply_text(f"HTTP {status}\n{pretty(data)}")


def main():
    app = Application.builder().token(os.environ["TELEGRAM_BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("id", cmd_id))
    app.add_handler(CommandHandler("redeem", cmd_redeem))
    app.run_polling()


if __name__ == "__main__":
    if not ALLOWED:
        sys.exit("Set ALLOWED_USER_IDS (comma-separated Telegram user IDs).")
    main()
