# ============================================
# Telegram Bot - Alcon Dev
# Author: Rizky Maulana (Alcon Dev)
# Description: A simple but functional
#              Telegram bot with commands
# ============================================

import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

# ── CONFIG ──────────────────────────────────
TOKEN = "YOUR_BOT_TOKEN_HERE"  # Replace with your token

# ── LOGGING ─────────────────────────────────
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# ── COMMANDS ────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.first_name
    await update.message.reply_text(
        f"👋 Hey {user}! Welcome to Alcon Dev Bot.\n\n"
        f"I'm a bot built by Rizky Maulana — a full-stack developer from Depok, Indonesia.\n\n"
        f"Type /help to see what I can do! 🚀"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 *Available Commands:*\n\n"
        "/start — Welcome message\n"
        "/help — Show this help menu\n"
        "/info — About this bot\n"
        "/contact — How to reach the developer\n"
        "/joke — Get a random programming joke 😄",
        parse_mode="Markdown"
    )


async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ℹ️ *About This Bot*\n\n"
        "This bot was built using Python & python-telegram-bot library.\n\n"
        "🛠 *Tech Stack:*\n"
        "• Python 3\n"
        "• python-telegram-bot\n"
        "• Hosted on a VPS/cloud server\n\n"
        "Built by *Rizky Maulana* — Alcon Dev 🚀",
        parse_mode="Markdown"
    )


async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📬 *Contact the Developer*\n\n"
        "👤 Rizky Maulana\n"
        "📧 alcondev.id@gmail.com\n"
        "🌐 https://alcondevid.github.io/alcondev.github.io\n"
        "💼 https://fiverr.com/alcondev\n\n"
        "Need a custom bot or automation? Let's talk! 💪",
        parse_mode="Markdown"
    )


async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    import random
    jokes = [
        "Why do programmers prefer dark mode?\n👉 Because light attracts bugs! 🐛",
        "Why did the developer go broke?\n👉 Because he used up all his cache! 💸",
        "A SQL query walks into a bar, walks up to two tables and asks...\n👉 'Can I join you?' 😂",
        "Why do Java developers wear glasses?\n👉 Because they don't C#! 🤓",
        "How many programmers does it take to change a light bulb?\n👉 None, that's a hardware problem! 💡",
    ]
    await update.message.reply_text(random.choice(jokes))


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(
        f"🤖 I received your message: *{text}*\n\n"
        f"I'm a simple bot. Type /help to see my commands!",
        parse_mode="Markdown"
    )


# ── MAIN ────────────────────────────────────

def main():
    print("🚀 Starting Alcon Dev Bot...")
    app = Application.builder().token(TOKEN).build()

    # Command handlers
    app.add_handler(CommandHandler("start",   start))
    app.add_handler(CommandHandler("help",    help_command))
    app.add_handler(CommandHandler("info",    info))
    app.add_handler(CommandHandler("contact", contact))
    app.add_handler(CommandHandler("joke",    joke))

    # Message handler (echo all non-command messages)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    print("✅ Bot is running! Press Ctrl+C to stop.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
