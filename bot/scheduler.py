import os
import requests
from telegram import Bot
from apscheduler.schedulers.blocking import BlockingScheduler
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
API_BASE = os.getenv("API_BASE_URL", "http://localhost:8000")

bot = Bot(token=BOT_TOKEN)
scheduler = BlockingScheduler()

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

@scheduler.scheduled_job("cron", hour=8, minute=0)
def send_daily_word():
    try:
        response = requests.get(f"{API_BASE}/word/today")
        word = response.json()
        bot.send_message(chat_id=CHAT_ID, text=format_word(word), parse_mode="Markdown")
        print(f"Sent word: {word['word']}")
    except Exception as e:
        print(f"Error sending word: {e}")

if __name__ == "__main__":
    print("Scheduler started — daily word at 08:00")
    scheduler.start()
