import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
API_BASE = os.getenv("API_BASE_URL", "http://localhost:8000")

def format_word(word: dict) -> str:
    return (
        f"🇩🇪 *Word of the Day*\n\n"
        f"*{word['word']}*\n"
        f"_{word['translation']}_\n\n"
        f"📝 *Example:*\n"
        f"{word['example_de']}\n"
        f"_{word['example_en']}_\n\n"
        f"🏷️ Category: `{word['category']}` | Grammar: `{word['grammar']}`"
    )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Welcome to *DeutschDaily!*\n\n"
        "I'll send you a German word every day.\n\n"
        "Commands:\n"
        "/word — Get today's word\n"
        "/category office — Word from office context\n"
        "/category social — Word from social context\n"
        "/category home — Word from home context\n"
        "/category automotive — Word from automotive/AI context",
        parse_mode="Markdown"
    )

async def word(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        response = requests.get(f"{API_BASE}/word/today")
        data = response.json()
        await update.message.reply_text(format_word(data), parse_mode="Markdown")
    except Exception as e:
        await update.message.reply_text("⚠️ Could not fetch word. Please try again later.")

async def category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /category <office|home|social|automotive>")
        return
    cat = context.args[0].lower()
    try:
        response = requests.get(f"{API_BASE}/word/random", params={"category": cat})
        data = response.json()
        if "error" in data:
            await update.message.reply_text(f"No words found for category: {cat}")
        else:
            await update.message.reply_text(format_word(data), parse_mode="Markdown")
    except Exception as e:
        await update.message.reply_text("⚠️ Could not fetch word. Please try again later.")

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("word", word))
    app.add_handler(CommandHandler("category", category))
    print("Bot is running...")
    app.run_polling()
