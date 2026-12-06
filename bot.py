
import os
import logging

from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters
from telegram.error import TelegramError

BOT_TOKEN = os.environ.get("BOT_TOKEN")
PROXY_URL = os.environ.get("PROXY_URL")

logging.basicConfig(level=logging.INFO)


async def delete_posted(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.effective_message

    if not message or not message.text:
        return

    # Только отдельное слово POSTED, без учета регистра
    if message.text.strip().casefold() != "posted":
        return

    target = message.reply_to_message

    if not target:
        print("POSTED: сообщение не является ответом.")
        return

    try:
        await target.delete()
        print("POSTED: сообщение успешно удалено.")
    except TelegramError as e:
        print(f"Ошибка удаления: {e}")


def main():
    if not BOT_TOKEN:
        print("Ошибка: BOT_TOKEN не указан!")
        return

    if not PROXY_URL:
        print("Ошибка: PROXY_URL не указан!")
        return

    app = (
        Application.builder()
        .token(BOT_TOKEN)
        .base_url(PROXY_URL)
        .build()
    )

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, delete_posted)
    )

    print("Bot started...")
    app.run_polling()


if __name__ == "__main__":
    main()
