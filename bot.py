import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سڵاو! 👋 خۆش هاتیت بۆ خزمەتگوزاری زیرەک.\n\n"
        "دەتوانم یارمەتیت بدەم لە:\n"
        "📄 سیمینار و ڕاپۆرت\n"
        "💻 خزمەتگوزاری تەکنەلۆژیا\n\n"
        "پرسیارەکەت بنووسە! ✍️"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text
    name = user.first_name or "میوان"
    
    logging.info(f"Message from {name}: {text}")
    
    await update.message.reply_text(
        f"سپاس {name}! ✅\n\n"
        f"پەیامەکەت وەرگیرا:\n«{text}»\n\n"
        "بەزووترین کات وەڵامت دەدرێتەوە. 🙏"
    )

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot is running...")
    app.run_polling()
