import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

logging.basicConfig(level=logging.INFO)

WELCOME = """سڵاو 👋

بەخێربێیت بۆ Rishanasibot ـی ڕەگناسێی زمانی کوردی.

وشەیەکی کوردی بنووسە بۆ ئەوەی بزانیت چی دەزانرێت دەربارەی ڕەگ و پێکهاتەکەی.

لە وەشانی یەکەمدا تەنها زانیارییە پشتڕاستکراوەکان وەردەگرین و هەموو گریمانەیەک بە ڕوونی وەک گریمانە نیشان دەدەین.
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(WELCOME)

async def word(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = (update.message.text or "").strip()
    await update.message.reply_text(
        f"وشەکەت وەرگیرا: «{text}»\n\n"
        "ئەم بەشە هێشتا لە قۆناغی دامەزراندندایە. لە قۆناغی داهاتوودا پایگای وشەکان و زانیارییە ڕەگناسێیەکان زیاد دەکرێن."
    )

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logging.exception("Unhandled exception", exc_info=context.error)


def main() -> None:
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, word))
    app.add_error_handler(error_handler)
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
