from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = 'ТВОЙ_ТОКЕН_ОТ_BOTFATHER'

MESSAGE = (
    "@mortemmedic1 @Tork099 @nenlem @rflnkpla14 @Alexxx9904 Микита "
    "@bdhalcf4 @dyrachao Денис\n\n"
    "Хто в кс?"
)

async def cs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text=MESSAGE)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler('cs', cs))
app.run_polling()
