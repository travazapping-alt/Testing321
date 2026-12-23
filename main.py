import os
import time
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("8862522609:AAESsbwR3yHDf5_5fS9QfH5sygvw6H1158s")  # Ya direct string: "YOUR_BOT_TOKEN"
START_TIME = time.time()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot alive hai! /ping bhejo uptime dekhne ke liye.")

async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uptime = int(time.time() - START_TIME)
    await update.message.reply_text(f"Pong! ✅\nUptime: {uptime} seconds")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("ping", ping))

print("Bot started...")
app.run_polling()
