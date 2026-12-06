
import os
import logging

from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)
from telegram.error import TelegramError


BOT_TOKEN = os.environ.get("BOT_TOKEN")
PROXY_URL = os.environ.get("PROXY_URL")


logging.basicConfig(
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger("music-bot")


async def delete_posted(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    message = update.effective_message

    if not message or not message.text:
        return

    text = message.text.strip()

    # Диагностика всех входящих сообщений
    logger.info("Получено сообщение: %r", text)

    # Строгое совпадение: только слово posted, без учета регистра
    if text.casefold() != "posted":
        logger.info("Игнорируем сообщение: %r", text)
        return

    logger.info("Найдено точное совпадение POSTED")

    target = message.reply_to_message

    if not target:
        logger.info("POSTED не является ответом на сообщение")
        return

    try:
        await target.delete()
        logger.info("Успешно удалено целевое сообщение")

    except TelegramError:
        logger.exception("Ошибка при удалении сообщения")


def main():
    if not BOT_TOKEN:
        logger.error("Не указан BOT_TOKEN!")
        return

    if not PROXY_URL:
        logger.error("Не указан PROXY_URL!")
        return

    logger.info("Используется прокси: %s", PROXY_URL)

    app = (
        Application.builder()
        .token(BOT_TOKEN)
        .base_url(PROXY_URL)
        .build()
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            delete_posted
        )
    )

    logger.info("Bot started...")
    app.run_polling()


if __name__ == "__main__":
    main()
